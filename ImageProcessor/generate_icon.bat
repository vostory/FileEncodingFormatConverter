@echo off
REM 自动生成ICO图标批处理脚本
REM 使用方法: generate_icon.bat [输入图片路径] [输出ICO文件路径] [可选: --sizes 16 32 48 ...]

REM 使用本地变量，避免影响调用者
setlocal
set "PYTHON_SCRIPT=generate_icon.py"

REM 检查Python是否已安装
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo 错误: 未找到Python，请确保Python已安装并添加到系统PATH中
    pause
    exit /b 1
)

REM 检查Python脚本是否存在
if not exist "%PYTHON_SCRIPT%" (
    echo 错误: 找不到Python脚本 %PYTHON_SCRIPT%
    pause
    exit /b 1
)

REM 检查参数数量
if "%~1"=="" (
    echo 使用方法: generate_icon.bat [输入图片路径] [输出ICO文件路径] [可选: --sizes 16 32 48 ...]
    echo 示例:
    echo   generate_icon.bat input.png output.ico
    echo   generate_icon.bat input.png output.ico --sizes 16 32 48 64
    pause
    exit /b 1
)

if "%~2"=="" (
    echo 错误: 缺少输出文件路径
    echo 使用方法: generate_icon.bat [输入图片路径] [输出ICO文件路径] [可选: --sizes 16 32 48 ...]
    pause
    exit /b 1
)

REM 执行Python脚本
python "%PYTHON_SCRIPT%" %1 %2 %3 %4 %5 %6 %7 %8 %9

pause

endlocal
