"""Desktop app with native window using PyWebView."""
import sys
import os
import threading
import time

# Determine base path for PyInstaller
def get_base_path():
    """Get the base path for resources, works with PyInstaller."""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        return sys._MEIPASS
    else:
        # Running as script
        return os.path.dirname(os.path.abspath(__file__))

# Set base path
BASE_PATH = get_base_path()

# Add paths for imports
sys.path.insert(0, BASE_PATH)

from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import subprocess
import platform

# Import backend modules
from backend.search.search_service import SearchService

# Create Flask app with correct paths
template_folder = os.path.join(BASE_PATH, 'desktop-ui', 'templates')
static_folder = os.path.join(BASE_PATH, 'desktop-ui', 'static')

print(f"[Debug] Base path: {BASE_PATH}")
print(f"[Debug] Template folder: {template_folder}")
print(f"[Debug] Static folder: {static_folder}")
print(f"[Debug] Template folder exists: {os.path.exists(template_folder)}")
print(f"[Debug] Static folder exists: {os.path.exists(static_folder)}")

app = Flask(__name__, 
            template_folder=template_folder,
            static_folder=static_folder)
CORS(app)

# Initialize search service
search_service = SearchService(enable_watcher=False)


@app.route('/')
def index():
    """Serve the main UI."""
    return render_template('index.html')


@app.route('/api/search', methods=['POST'])
def search():
    """Search for files."""
    data = request.json
    query = data.get('query', '')
    
    if not query:
        return jsonify({'results': []})
    
    results = search_service.search(query)
    
    # Convert SearchResult objects to dictionaries
    results_dict = [
        {
            'name': r.name,
            'path': r.path,
            'extension': r.extension,
            'modified_time': r.modified_time,
            'score': r.score
        }
        for r in results
    ]
    
    return jsonify({'results': results_dict})


@app.route('/api/stats', methods=['GET'])
def stats():
    """Get index statistics."""
    stats = search_service.get_stats()
    return jsonify(stats)


@app.route('/api/open-file', methods=['POST'])
def open_file():
    """Open a file with default application."""
    data = request.json
    file_path = data.get('path', '')
    
    if not file_path or not os.path.exists(file_path):
        return jsonify({'success': False, 'error': 'File not found'})
    
    try:
        if platform.system() == 'Windows':
            os.startfile(file_path)
        elif platform.system() == 'Darwin':  # macOS
            subprocess.run(['open', file_path])
        else:  # Linux
            subprocess.run(['xdg-open', file_path])
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/open-folder', methods=['POST'])
def open_folder():
    """Open file location in file explorer."""
    data = request.json
    file_path = data.get('path', '')
    
    if not file_path or not os.path.exists(file_path):
        return jsonify({'success': False, 'error': 'File not found'})
    
    try:
        folder_path = os.path.dirname(file_path)
        
        if platform.system() == 'Windows':
            subprocess.run(['explorer', '/select,', file_path])
        elif platform.system() == 'Darwin':  # macOS
            subprocess.run(['open', '-R', file_path])
        else:  # Linux
            subprocess.run(['xdg-open', folder_path])
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/settings')
def settings_page():
    """Serve the settings page."""
    return render_template('settings.html')


@app.route('/api/settings/directories', methods=['GET'])
def get_directories():
    """Get list of indexed directories."""
    from backend.config.user_settings import UserSettings
    settings = UserSettings()
    return jsonify({'directories': settings.get_indexed_directories()})


@app.route('/api/settings/excluded', methods=['GET'])
def get_excluded():
    """Get list of excluded directories."""
    from backend.config.config import Config
    return jsonify({'excluded': sorted(list(Config.EXCLUDED_DIRS))})


@app.route('/api/settings/directories/add', methods=['POST'])
def add_directory():
    """Add a directory to index."""
    from backend.config.user_settings import UserSettings
    from backend.indexer.indexer import FileIndexer
    from backend.database.database import Database
    
    data = request.json
    directory = data.get('directory', '')
    
    if not directory:
        return jsonify({'success': False, 'error': 'No directory provided'})
    
    # Validate directory
    if not os.path.exists(directory):
        return jsonify({'success': False, 'error': 'Directory does not exist'})
    
    if not os.path.isdir(directory):
        return jsonify({'success': False, 'error': 'Path is not a directory'})
    
    # Add to settings
    settings = UserSettings()
    if not settings.add_directory(directory):
        return jsonify({'success': False, 'error': 'Failed to add directory'})
    
    # Index the directory
    try:
        indexer = FileIndexer()
        db = Database()
        
        total_indexed = 0
        for batch in indexer.index_directories([directory]):
            inserted = db.insert_files(batch)
            total_indexed += inserted
        
        db.close()
        
        # Reload search service
        search_service._load_index()
        
        return jsonify({'success': True, 'count': total_indexed})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/settings/directories/remove', methods=['POST'])
def remove_directory():
    """Remove a directory from index."""
    from backend.config.user_settings import UserSettings
    from backend.database.database import Database
    
    data = request.json
    directory = data.get('directory', '')
    
    if not directory:
        return jsonify({'success': False, 'error': 'No directory provided'})
    
    # Remove from settings
    settings = UserSettings()
    if not settings.remove_directory(directory):
        return jsonify({'success': False, 'error': 'Directory not in index'})
    
    # Remove files from database
    try:
        db = Database()
        cursor = db.conn.cursor()
        cursor.execute("DELETE FROM files WHERE path LIKE ?", (f"{directory}%",))
        db.conn.commit()
        deleted = cursor.rowcount
        db.close()
        
        # Reload search service
        search_service._load_index()
        
        return jsonify({'success': True, 'count': deleted})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/settings/reindex', methods=['POST'])
def reindex_all():
    """Reindex all configured directories."""
    from backend.config.user_settings import UserSettings
    from backend.indexer.indexer import FileIndexer
    from backend.database.database import Database
    
    settings = UserSettings()
    directories = settings.get_indexed_directories()
    
    if not directories:
        return jsonify({'success': False, 'error': 'No directories configured'})
    
    try:
        indexer = FileIndexer()
        db = Database()
        
        # Clear existing index
        db.clear_index()
        
        # Reindex all directories
        total_indexed = 0
        for batch in indexer.index_directories(directories):
            inserted = db.insert_files(batch)
            total_indexed += inserted
        
        db.close()
        
        # Reload search service
        search_service._load_index()
        
        return jsonify({'success': True, 'count': total_indexed})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


def run_server():
    """Run the Flask server."""
    app.run(host='127.0.0.1', port=5000, debug=False, threaded=True)


def set_windows_icon(icon_path):
    """Set the taskbar icon on Windows."""
    try:
        import ctypes
        # Tell Windows to use our custom icon for the taskbar
        myappid = 'com.fastsearch.app.1.0'  # Arbitrary string
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except:
        pass


def main():
    """Main entry point with native desktop window."""
    try:
        import webview
        
        # Get icon path first
        if getattr(sys, 'frozen', False):
            # Running as exe
            icon_path = os.path.join(sys._MEIPASS, 'assets', 'icon.ico')
        else:
            # Running as script
            icon_path = os.path.join(os.path.dirname(__file__), 'assets', 'icon.ico')
        
        # Check if icon exists
        if not os.path.exists(icon_path):
            icon_path = None
        
        # Set Windows taskbar icon
        if icon_path and platform.system() == 'Windows':
            set_windows_icon(icon_path)
        
        # Start Flask in background thread
        flask_thread = threading.Thread(target=run_server, daemon=True)
        flask_thread.start()
        
        # Wait for server to start
        time.sleep(2)
        
        # Create native desktop window
        window = webview.create_window(
            'Fast Search',
            'http://127.0.0.1:5000',
            width=1200,
            height=800,
            resizable=True,
            fullscreen=False,
            min_size=(800, 600),
            background_color='#1a1a1a'
        )
        
        # Start the GUI with custom icon (this blocks until window is closed)
        if icon_path:
            webview.start(icon=icon_path)
        else:
            webview.start()
        
    except ImportError:
        # Fallback if pywebview not installed
        print("PyWebView not installed. Opening in browser...")
        print("Install with: pip install pywebview")
        
        import webbrowser
        
        # Start Flask in background
        flask_thread = threading.Thread(target=run_server, daemon=True)
        flask_thread.start()
        
        time.sleep(2)
        webbrowser.open('http://127.0.0.1:5000')
        
        # Keep running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nShutting down...")


if __name__ == '__main__':
    main()
