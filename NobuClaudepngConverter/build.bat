@echo off
setlocal enabledelayedexpansion
title NobuClaudepngConverter - Build EXE

echo.
echo  ========================================
echo   NobuClaudepngConverter -- Build EXE
echo  ========================================
echo.

:: Controlla Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRORE] Python non trovato. Installa Python 3.10+ da python.org
    pause & exit /b 1
)
echo [OK] Python trovato

:: Installa dipendenze di build e di runtime
echo.
echo [1/5] Installazione PyInstaller...
python -m pip install pyinstaller --quiet
if errorlevel 1 ( echo [ERRORE] PyInstaller & pause & exit /b 1 )
echo [OK] PyInstaller

echo [2/5] Installazione svglib + reportlab...
python -m pip install svglib reportlab rlPyCairo --quiet
if errorlevel 1 ( echo [ERRORE] svglib/reportlab & pause & exit /b 1 )
echo [OK] svglib + reportlab

echo [3/5] Installazione html2image...
python -m pip install html2image --quiet
if errorlevel 1 ( echo [ERRORE] html2image & pause & exit /b 1 )
echo [OK] html2image

echo [4/5] Installazione Pillow (richiesta da svglib)...
python -m pip install Pillow --quiet
echo [OK] Pillow

:: Build con PyInstaller
echo.
echo [5/5] Build EXE con PyInstaller...
echo      (potrebbe richiedere 1-3 minuti)
echo.

python -m PyInstaller ^
    --noconfirm ^
    --windowed ^
    --onefile ^
    --name "NobuClaudepngConverter" ^
    --icon "NobuClaudepngConverter.ico" ^
    --add-data "NobuClaudepngConverter.ico;." ^
    --collect-all svglib ^
    --collect-all reportlab ^
    --collect-all html2image ^
    --collect-all rlPyCairo ^
    --hidden-import "cairo" ^
    --hidden-import "svglib.svglib" ^
    --hidden-import "reportlab.graphics.renderPM" ^
    --hidden-import "reportlab.rl_config" ^
    --hidden-import "html2image" ^
    --hidden-import "PIL" ^
    --hidden-import "PIL.Image" ^
    NobuClaudepngConverter.py

if errorlevel 1 (
    echo.
    echo [ERRORE] Build fallita. Controlla i messaggi sopra.
    pause & exit /b 1
)

echo.
echo  ========================================
echo   BUILD COMPLETATA!
echo  ========================================
echo.
echo   Il file EXE si trova in:
echo   dist\NobuClaudepngConverter.exe
echo.
echo   Note:
echo   - SVG: convertito via svglib (bundlato)
echo   - HTML: richiede Chrome installato sul sistema
echo   - Il pulsante "Installa dipendenze" NON appare nell'EXE
echo     (non necessario, tutto e' gia' incluso)
echo.

:: Apri la cartella dist
explorer dist 2>nul

pause
