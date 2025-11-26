@echo off
echo ===========================================
echo Network Shield - Web Application Startup
echo ===========================================

echo.
echo Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Installing required packages...
pip install -r requirements.txt

echo.
echo Generating sample dataset (if not exists)...
if not exist "network_intrusion_dataset.csv" (
    python generate_sample_data.py
) else (
    echo Sample dataset already exists.
)

echo.
echo Starting Network Shield Web Application...
echo.
echo Web Interface: http://localhost:5000
echo Spark UI: http://localhost:4040 (when Spark is initialized)
echo.
echo Press Ctrl+C to stop the application
echo ===========================================
python web_app.py
