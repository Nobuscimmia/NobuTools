@echo off
title Compilazione NobuSequenzialRename
echo ============================================
echo    NobuSequenzialRename - Compilazione EXE
echo ============================================
echo.

:: Controlla Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRORE] Python non trovato.
    echo          Scaricalo da https://www.python.org
    echo          Durante l'installazione spunta "Add Python to PATH"
    pause
    exit /b 1
)

:: Controlla Pillow
echo [1/4] Controllo dipendenze...
pip show pillow >nul 2>&1
if errorlevel 1 (
    echo     Installo Pillow...
    pip install pillow -q
)

:: Installa PyInstaller
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo     Installo PyInstaller...
    pip install pyinstaller -q
)

:: Genera icona .ico
echo [2/4] Generazione icona...
python make_icon.py
if not exist NobuSequenzialRename.ico (
    echo [AVVISO] Icona non generata, continuo senza...
    set ICO_FLAG=
) else (
    set ICO_FLAG=--icon NobuSequenzialRename.ico
)

:: Compila EXE
echo [3/4] Compilazione (1-2 minuti)...
pyinstaller --onefile --windowed --name "NobuSequenzialRename" %ICO_FLAG% NobuSequenzialRename.py

:: Copia icona nella dist per il programma
if exist NobuSequenzialRename.ico (
    copy /y NobuSequenzialRename.ico dist\ >nul 2>&1
)

:: Risultato
echo.
if exist dist\NobuSequenzialRename.exe (
    echo [4/4] SUCCESSO!
    echo       Il file si trova in: dist\NobuSequenzialRename.exe
    echo.
    start dist
) else (
    echo [ERRORE] Compilazione fallita.
)

pause
