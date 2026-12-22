@echo off
setlocal
cd /d "%~dp0"
py -3 -c "import tkinter,struct;assert struct.calcsize('P')==8" >nul 2>&1
if not errorlevel 1 (
  start "" pyw -3 "%~dp0launch.pyw"
  exit /b
)
python -c "import tkinter,struct;assert struct.calcsize('P')==8" >nul 2>&1
if not errorlevel 1 (
  start "" pythonw "%~dp0launch.pyw"
  exit /b
)
echo Install 64-bit Python 3.11 or newer with Tcl/Tk and the Python launcher.
echo https://www.python.org/downloads/windows/
pause
