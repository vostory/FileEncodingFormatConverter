@echo off
setlocal

chcp 65001

set "SCRIPT_NAME=encoding_converter.py"
set "OUTPUT_NAME=EncodingConverter"
set "ICON_FILE=app_icon.ico"
set "VERSION_FILE=version_info.txt"

echo [+] 检查并生成图标...
if not exist "%ICON_FILE%" (
    echo [-] 图标不存在，正在生成...
    python generate_icon.py
)

if not exist "%ICON_FILE%" (
    echo [-] 图标生成失败！
    pause
    exit /b 1
)

if not exist "%VERSION_FILE%" (
    echo [-] 版本信息文件 %VERSION_FILE% 不存在！
    pause
    exit /b 1
)

echo [+] 检查依赖...
pip install pyinstaller chardet pillow -q

if not exist "%SCRIPT_NAME%" (
    echo [-] 主程序 %SCRIPT_NAME% 未找到！
    pause
    exit /b 1
)

:: 清理
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "%OUTPUT_NAME%.spec" del "%OUTPUT_NAME%.spec"

echo [+] 开始打包，嵌入图标和版本信息...

pyinstaller ^
  --onefile ^
  --windowed ^
  --name "%OUTPUT_NAME%" ^
  --icon "%ICON_FILE%" ^
  --version-file "%VERSION_FILE%" ^
  --clean ^
  "%SCRIPT_NAME%"

if %errorlevel% equ 0 (
    echo [+] 打包成功！
    echo [+] 可执行文件: dist\%OUTPUT_NAME%.exe
    explorer "dist"
) else (
    echo [-] 打包失败！
)

pause