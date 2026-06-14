@echo off
cd /d "C:\Users\Admin\Documents\plane game"
echo ========================================== 
echo   像素之翼 启动诊断
echo ==========================================
echo.
echo [1] Python版本:
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" --version
echo.
echo [2] Pygame检查:
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" -c "import pygame; print('OK:', pygame.ver)"
echo.
echo [3] 语法检查:
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" -c "import py_compile; py_compile.compile('pixel_wings.py', doraise=True); print('OK')"
echo.
echo [4] 启动游戏...
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" pixel_wings.py
echo.
echo 游戏退出码: %errorlevel%
echo.
pause