@echo off
REM 自动打包Python程序的批处理脚本

chcp 65001

set "PYTHON_SCRIPT=image_processor.py"
set "APP_NAME=ImageProcessor"

REM 生成测试图片作为图标源
python create_test_image.py

REM 生成ICO图标
call generate_icon.bat test_input.png test_output.ico

REM 检查Python是否已安装
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo 错误: 未找到Python，请确保Python已安装并添加到系统PATH中
    pause
    exit /b 1
)

REM 检查PyInstaller是否已安装
pip list | findstr "pyinstaller" >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo 正在安装PyInstaller...
    pip install pyinstaller
    if %ERRORLEVEL% neq 0 (
        echo 错误: PyInstaller安装失败
        pause
        exit /b 1
    )
    echo PyInstaller安装成功
)

REM 清理旧的打包文件（可选，可根据需要注释掉）
echo 清理旧的打包文件...
if exist "dist" rmdir /s /q "dist"
if exist "build" rmdir /s /q "build"
if exist "%APP_NAME%.spec" del /q "%APP_NAME%.spec"

REM 开始打包
echo 正在打包Python程序...
echo 打包命令: pyinstaller --name "%APP_NAME%" --onefile --windowed --icon="test_output.ico" "%PYTHON_SCRIPT%"

pyinstaller ^
    --name "%APP_NAME%" ^
    --onefile ^
    --windowed ^
    --icon="test_output.ico" ^
    "%PYTHON_SCRIPT%"

if %ERRORLEVEL% neq 0 (
    echo 错误: 打包失败
    pause
    exit /b 1
)

REM 打包成功
 echo 打包成功！
 echo 可执行文件路径: dist\%APP_NAME%.exe
 echo 日志文件: build\%APP_NAME%\warn-%APP_NAME%.txt

REM 打开输出目录（可选，可根据需要注释掉）
REM start dist

pause
