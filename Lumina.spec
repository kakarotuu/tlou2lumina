# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['ui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

# Lumina is a Qt Widgets application; these optional Qt modules and plugins
# are unrelated to its UI and add several megabytes to the one-file bundle.
_unused_qt_parts = (
    "pyside6\\qt6pdf.dll",
    "pyside6\\qt6qml.dll",
    "pyside6\\qt6qmlmeta.dll",
    "pyside6\\qt6qmlmodels.dll",
    "pyside6\\qt6qmlworkerscript.dll",
    "pyside6\\qt6quick.dll",
    "pyside6\\qt6virtualkeyboard.dll",
    "pyside6\\opengl32sw.dll",
    "pyside6\\plugins\\imageformats\\qpdf.dll",
    "pyside6\\plugins\\imageformats\\qicns.dll",
    "pyside6\\plugins\\imageformats\\qsvg.dll",
    "pyside6\\plugins\\imageformats\\qgif.dll",
    "pyside6\\plugins\\imageformats\\qtga.dll",
    "pyside6\\plugins\\imageformats\\qtiff.dll",
    "pyside6\\plugins\\imageformats\\qwbmp.dll",
    "pyside6\\plugins\\platforminputcontexts\\qtvirtualkeyboardplugin.dll",
    "pyside6\\plugins\\platforms\\qdirect2d.dll",
    "pyside6\\plugins\\platforms\\qminimal.dll",
    "pyside6\\plugins\\platforms\\qoffscreen.dll",
    "pyside6\\plugins\\networkinformation\\qnetworklistmanager.dll",
)
a.binaries = [
    entry for entry in a.binaries
    if not (
        entry[0].replace("/", "\\").casefold().startswith("pyside6\\translations\\")
        or any(part in entry[0].replace("/", "\\").casefold() for part in _unused_qt_parts)
    )
]
a.datas = [
    entry for entry in a.datas
    if not entry[0].replace("/", "\\").casefold().startswith("pyside6\\translations\\")
]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Lumina',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['Lumina.ico'],
)
