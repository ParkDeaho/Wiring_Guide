@echo off
setlocal

set "SCRIPT_DIR=%~dp0"
set "PYTHON_EXE=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

if exist "%PYTHON_EXE%" goto check_pyinstaller

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PYTHON_EXE=py"
  goto check_pyinstaller
)

where python >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PYTHON_EXE=python"
  goto check_pyinstaller
)

echo Python executable was not found.
echo Install Python 3.10 or newer, then run this file again.
pause
exit /b 1

:check_pyinstaller
"%PYTHON_EXE%" -m PyInstaller --version >nul 2>nul
if %ERRORLEVEL%==0 goto build

echo PyInstaller is not installed for:
echo   %PYTHON_EXE%
echo.
echo Install it with:
echo   "%PYTHON_EXE%" -m pip install pyinstaller pillow
echo.
echo After installation, run this file again.
pause
exit /b 1

:build
pushd "%SCRIPT_DIR%"
"%PYTHON_EXE%" -m PyInstaller --clean --noconfirm make_wiring_guide.spec
set "EXIT_CODE=%ERRORLEVEL%"
popd

if not "%EXIT_CODE%"=="0" (
  echo.
  echo EXE build failed.
  pause
  exit /b %EXIT_CODE%
)

echo.
echo EXE build complete:
echo   %SCRIPT_DIR%make_wiring_guide.exe
echo.
echo Keep the EXE inside Guide\tools so it can find:
echo   Guide\codex_work_instruction
echo   Guide\templates
echo   Guide\input
echo   Guide\output
pause
exit /b 0
