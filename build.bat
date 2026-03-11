@echo off
echo ========================================
echo    L2 XML Creator - Build Script
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Install Python 3.8+ and add to PATH.
    pause
    exit /b 1
)

echo [1/3] Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies!
    pause
    exit /b 1
)

echo.
echo [2/3] Building executable...
pyinstaller --noconfirm --onefile --windowed ^
    --name "L2XMLCreator" ^
    --add-data "src;src" ^
    src\main.py

if %errorlevel% neq 0 (
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Done!
echo Executable: dist\L2XMLCreator.exe
echo.
pause

