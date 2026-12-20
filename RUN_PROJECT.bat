@echo off
setlocal
cd /d "%~dp0"
rem Packages go in a separate folder so this project folder stays small and clean.
if not defined TASK02_VENV set "TASK02_VENV=%USERPROFILE%\.venvs\task02-baseline"
set "PY=%TASK02_VENV%\Scripts\python.exe"

echo === Step 1 of 2: set up Python packages (first run needs internet) ===
if not exist "%PY%" (
  py -3 -m venv "%TASK02_VENV%" 2>nul || python -m venv "%TASK02_VENV%" || goto failed
)
"%PY%" -m pip install --quiet --disable-pip-version-check -r requirements.txt || goto failed

echo === Step 2 of 2: run the notebook ===
"%PY%" run_notebook.py || goto failed

echo.
type validation\validation_log.txt | findstr /c:"cases passed"
echo Finished. Opening output\baseline_notebook.html
if not defined TASK02_NO_OPEN start "" "output\baseline_notebook.html"
pause
exit /b 0

:failed
echo.
echo Something went wrong. Read the message above.
echo You need Python 3.12 or newer, and internet for the first run.
pause
exit /b 1