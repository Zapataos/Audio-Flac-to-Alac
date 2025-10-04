@echo off
title Convertidor FLAC a ALAC

REM Activar entorno virtual
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo ADVERTENCIA: Entorno virtual no encontrado
    echo Ejecuta setup.bat primero
    echo.
)

REM Ejecutar el convertidor
python flac_to_alac_converter.py %*

echo.
echo Presiona cualquier tecla para salir...
pause >nul