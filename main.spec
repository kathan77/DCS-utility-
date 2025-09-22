# -*- mode: python ; coding: utf-8 -*-

import os
from PyInstaller.utils.hooks import collect_submodules

block_cipher = None

# Collect all submodules from your packages (optional, but safer)
hidden_imports = (
    collect_submodules('core') +
    collect_submodules('ui') +
    collect_submodules('utils')
)

# Data files to include
datas = [
    ('data', 'data')                 # Include entire data folder in 'data' folder next to exe
]

a = Analysis(
    ['main.py'],
    pathex=[os.path.abspath('.')],   # Current directory
    binaries=[],
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=False,
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,   # Change to True if you want console window
    icon=None,       # Add 'icon="app.ico"' if you have an icon file
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    name='main'
)
