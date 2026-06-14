@echo off
echo ==========================================
echo   修复 Python 权限 - 请以管理员身份运行
echo ==========================================
echo.

echo [1] 获取 Python 目录所有权...
takeown /F "C:\Users\Admin\AppData\Local\Programs\Python\Python313" /A /R /D Y
echo.

echo [2] 授予完全访问权限...
icacls "C:\Users\Admin\AppData\Local\Programs\Python\Python313" /grant Administrators:F /T
icacls "C:\Users\Admin\AppData\Local\Programs\Python\Python313" /grant Users:F /T
icacls "C:\Users\Admin\AppData\Local\Programs\Python\Python313" /grant Everyone:F /T
echo.

echo [3] 验证权限...
icacls "C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe"
echo.

echo [4] 测试 Python...
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" --version
echo.

echo ==========================================
echo   完成！按任意键退出...
echo ==========================================
pause