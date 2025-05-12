# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['musicportfolio.py'],
    pathex=[],
    binaries=[],
    datas=[('./AudioFiles', '.')],
    hiddenimports=[],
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
    a.binaries,
    Tree('../Music Portfolio/AudioFiles', prefix='AudioFiles/'),
    a.zipfiles,
    a.datas,
    [],
    name='musicportfolio',
    debug=True,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
app = BUNDLE(
    exe,
    name='musicportfolio.app',
    icon=None,
    bundle_identifier=None,
)
