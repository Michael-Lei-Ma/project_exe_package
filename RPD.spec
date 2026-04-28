# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['regulatoryPlatformDataAnalysis\\script\\recoveryProgressDetails.py'],
    pathex=['./regulatoryPlatformDataAnalysis'],
    binaries=[],
    datas=[('regulatoryPlatformDataAnalysis/config', 'config'), ('regulatoryPlatformDataAnalysis/data', 'data'), ('regulatoryPlatformDataAnalysis/sql', 'sql'), ('regulatoryPlatformDataAnalysis/tools', 'tools'), ('regulatoryPlatformDataAnalysis/script', 'script')],
    hiddenimports=['tools.apiRequest', 'tools.fileOperation', 'tools.getEnvVariable', 'tools.paramsFormat', 'script.newProcessLogin'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='RPD',
    debug=False,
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
