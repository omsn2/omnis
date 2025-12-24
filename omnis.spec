# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Omnis
Creates a standalone executable with all dependencies bundled
"""

block_cipher = None

a = Analysis(
    ['desktop_native_app.py'],  # Native window version!
    pathex=[],
    binaries=[],
    datas=[
        ('desktop-ui/templates', 'desktop-ui/templates'),
        ('desktop-ui/static', 'desktop-ui/static'),
        ('assets', 'assets'),
        ('README.md', '.'),
        ('LICENSE', '.'),
        ('README-USERS.txt', '.'),
    ],
    hiddenimports=[
        'flask',
        'flask_cors',
        'rapidfuzz',
        'watchdog',
        'watchdog.observers',
        'watchdog.events',
        'pystray',
        'PIL',
        'PIL._tkinter_finder',
        'keyboard',
        'sqlite3',
        'threading',
        'webbrowser',
        'time',
        'webview',  # PyWebView for native window!
        # Desktop UI module
        'app',
        # Backend modules
        'backend',
        'backend.config',
        'backend.config.config',
        'backend.config.user_settings',
        'backend.database',
        'backend.database.database',
        'backend.indexer',
        'backend.indexer.indexer',
        'backend.search',
        'backend.search.search_service',
        'backend.search.search_result',
        'backend.utils',
        'backend.utils.file_utils',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'tkinter',
        'matplotlib',
        'numpy',
        'pandas',
        'scipy',
        'pytest',
        'IPython',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Omnis',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Show console window to see errors
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets\\icon.ico',
)
