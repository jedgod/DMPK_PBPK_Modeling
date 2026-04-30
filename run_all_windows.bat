@echo off
echo Running tests...
python -m pytest tests/ -v
if errorlevel 1 (
    echo Tests failed. Aborting workflow.
    pause
    exit /b 1
)
echo.
echo Running full simulation workflow...
python run_all.py
pause
