# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [
    ('absolut_ai/BUILD_VERSION', 'absolut_ai'),
    ('absolut_ai/CANAL', 'absolut_ai'),
    ('absolut_ai/key.bin', 'absolut_ai'),
    ('absolut_ai/assets', 'absolut_ai/assets'),
    ('absolut_ai/ui', 'absolut_ai/ui'),
]
binaries = []
hiddenimports = [
    'certifi',
    'gi',
    'gi.repository.Gtk',
    'gi.repository.WebKit2',
    'gi.repository.Gdk',
    'gi.repository.GLib',
]

for pkg in ('certifi',):
    try:
        pkg_datas, pkg_bins, pkg_hidden = collect_all(pkg)
        datas += pkg_datas
        binaries += pkg_bins
        hiddenimports += pkg_hidden
    except Exception:
        pass

a = Analysis(
    ['entry.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['webview', 'pythonnet', 'clr_loader', 'bottle', 'tkinter'],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='GambiarraAPI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    contents_directory='_internal',
    icon='absolut_ai/assets/icon-256.png',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='GambiarraAPI-Linux',
)
