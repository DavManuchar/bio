# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['c:/py/bio/cellular automaton.py'],  # твой скрипт
    pathex=[],
    binaries=[],
    datas=[('c:/py/bio/img', 'img')],  # добавляем папку с картинками
    hiddenimports=[],
    excludes=['numpy', 'scipy', 'matplotlib', 'tkinter', 'pyTelegramBotAPI', 'PyTMX', 'requests', 'pywin32-ctypes', 'setuptools', 'urllib3', 'idna'],  # сюда пиши всё, что не нужно
    noarchive=False
)

pyz = PYZ(
    a.pure,
    a.zipped_data,
    cipher=block_cipher
)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='cellular_automaton',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,  # включи сжатие UPX
    console=False,  # если хочешь с GUI
    icon='c:/py/bio/img/ico.ico'  # иконка
)
