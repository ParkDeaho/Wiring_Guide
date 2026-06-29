@echo off
setlocal

set "SCRIPT_DIR=%~dp0"
set "PYTHON_EXE=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

if exist "%PYTHON_EXE%" goto run

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PYTHON_EXE=py"
  goto run
)

where python >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PYTHON_EXE=python"
  goto run
)

echo Python executable was not found.
echo Install Python or run this from the Codex runtime environment.
pause
exit /b 1

:run
"%PYTHON_EXE%" "%SCRIPT_DIR%make_wiring_guide.py" %*
set "EXIT_CODE=%ERRORLEVEL%"
if not "%EXIT_CODE%"=="0" pause
exit /b %EXIT_CODE%
