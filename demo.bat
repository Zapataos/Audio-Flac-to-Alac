@echo off
title Demo - Convertidor FLAC a ALAC

echo.
echo ====================================
echo   DEMO - Convertidor FLAC a ALAC
echo ====================================
echo.

REM Verificar si el entorno está configurado
if not exist ".venv\Scripts\activate.bat" (
    echo ERROR: Entorno virtual no encontrado
    echo.
    echo Por favor ejecuta primero: install_complete.bat
    echo.
    pause
    exit /b 1
)

REM Activar entorno virtual
call .venv\Scripts\activate.bat

REM Verificar archivos FLAC
if not exist "Archivos_Flac\*.flac" (
    echo INFORMACIÓN: No hay archivos FLAC en la carpeta 'Archivos_Flac'
    echo.
    echo Los siguientes archivos están disponibles para mover:
    dir "Archivos_Flac" /b 2>nul
    echo.
    echo ¿Deseas continuar con la demo? (s/n)
    set /p continue=
    if /i not "%continue%"=="s" (
        echo Demo cancelada.
        pause
        exit /b 0
    )
)

REM Ejecutar demo
python demo.py

echo.
echo ====================================
echo Presiona cualquier tecla para salir...
pause >nul