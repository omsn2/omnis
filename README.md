# Omnis - All Your Files, Instantly

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)
[![Version](https://img.shields.io/badge/Version-1.0.0-brightgreen.svg)](VERSION.txt)

**Omnis** is a lightning-fast desktop file search application for Windows with a beautiful native interface. Find any file on your computer in milliseconds.

## ✨ Features

- ⚡ **Lightning Fast** - Search thousands of files in milliseconds
- 🎨 **Native Desktop UI** - Beautiful, responsive interface (not browser-based)
- 🔍 **Smart Search** - Fuzzy matching finds what you're looking for
- � **Multiple Directories** - Index and search across multiple folders
- 🎯 **Quick Actions** - Open files or folders with one click
- ⚙️ **Customizable** - Configure indexed directories and exclusions
- 🪶 **Lightweight** - Minimal system resource usage
- � **100% Private** - All data stays on your computer

## 🚀 Quick Start

### For Users (Installer)

1. Download `Omnis_Setup_v1.0.0.exe` from [Releases](https://github.com/yourusername/omnis/releases)
2. Run the installer
3. Launch Omnis from Start Menu or Desktop
4. Add directories to index in Settings
5. Start searching!

### For Developers

```bash
# Clone the repository
git clone https://github.com/yourusername/omnis.git
cd omnis

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python desktop_native_app.py
```

## 📖 Usage

### First Time Setup

1. **Launch Omnis** from Start Menu or Desktop
2. **Add Directories** to index:
   - Click the ⚙️ Settings icon
   - Click "Add Directory"
   - Select folders you want to search (e.g., Documents, Downloads)
   - Click "Index Directory"
3. **Start Searching!**
   - Type in the search box
   - Results appear instantly
   - Click any result to open the file

### Search Tips

- Type partial names: "dcmnt" finds "document.pdf"
- Search is case-insensitive
- Results are ranked by relevance
- Press `Esc` to clear search

### File Actions

- **Single Click** - Select file
- **Double Click** - Open file with default application
- **Right Click** - Context menu
  - Open File
  - Open Folder Location
  - Copy Path

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **Database**: SQLite
- **Search Engine**: RapidFuzz (fuzzy matching)
- **Native UI**: PyWebView
- **Packaging**: PyInstaller
- **Installer**: Inno Setup

## 📊 Performance

| Metric | Result |
|--------|--------|
| **Search Speed** | <1ms |
| **Memory Usage** | ~50MB |
| **CPU (Idle)** | <1% |
| **Files Tested** | 14,000+ |

## ⚙️ Configuration

### Indexed Directories
- Add/remove directories in Settings
- Changes are indexed automatically
- Supports multiple drives

### Excluded Folders
System folders are automatically excluded:
- `$Recycle.Bin`, `Windows`, `AppData`
- `node_modules`, `.git`, `__pycache__`
- And more...

## 🏗️ Building from Source

### Build the Executable

```bash
# Activate virtual environment
venv\Scripts\activate

# Build with PyInstaller
pyinstaller --clean omnis.spec
```

Output: `dist\Omnis.exe`

### Create the Installer

1. Install [Inno Setup](https://jrsoftware.org/isdl.php)
2. Compile the installer:
```bash
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

Output: `installer-output\Omnis_Setup_v1.0.0.exe`

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
Copyright (c) 2025 Omkar S N

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## � Support

For issues, questions, or feature requests:
- **GitHub Issues**: [Create an issue](https://github.com/yourusername/omnis/issues)
- **Email**: [Your Email]

## 🙏 Acknowledgments

- **RapidFuzz** - Lightning-fast fuzzy matching
- **PyWebView** - Native desktop windows
- **Flask** - Web framework
- **Inno Setup** - Professional installer

## 🔮 Future Enhancements

- [ ] File content search (search inside files)
- [ ] Global hotkey (Ctrl+Space from anywhere)
- [ ] System tray integration
- [ ] Auto-start with Windows
- [ ] Dark/Light theme toggle
- [ ] File preview pane
- [ ] Recent searches history

---

**Made with ❤️ by Omkar S N**

*Omnis - All your files, instantly*
