# -*- mode: python ; coding: utf-8 -*-
import sys
import os
from PyInstaller.utils.hooks import collect_data_files

block_cipher = None

# Detect OS
is_win = sys.platform.startswith('win')

# Assets to include
# Format: (source, destination)
added_files = [
    ('frontend_dist', 'dist'),          # React Frontend build
]

# Note: templates/ and uploads/ and output/ will NOT be bundled INSIDE the exe 
# if we want them to be editable/portable outside. 
# We handle their creation/paths in main.py using get_external_path.

a = Analysis(
    ['backend/main.py'],
    pathex=[],
    binaries=[],
    datas=added_files,
    hiddenimports=['uvicorn.logging', 'uvicorn.loops', 'uvicorn.loops.auto', 'uvicorn.protocols', 'uvicorn.protocols.http', 'uvicorn.protocols.http.auto', 'uvicorn.protocols.websockets', 'uvicorn.protocols.websockets.auto', 'uvicorn.lifespan', 'uvicorn.lifespan.on', 'uvicorn.lifespan.off'],
    hookspath=[],
    hooksconfig={},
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
    exclude_binaries=True,
    name='AppEstampacion',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True, # Set to False for windowed mode (no console)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None, # 'app_icon.ico' if is_win else 'app_icon.icns',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='AppEstampacion',
)

app = BUNDLE(
    coll,
    name='AppEstampacion.app',
    icon=None, # 'app_icon.icns',
    bundle_identifier=None,
)
