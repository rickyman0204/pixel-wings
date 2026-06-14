@echo off
chcp 936 >nul 2>&1
cd /d "C:\Users\Admin\Documents\plane game"
echo %date% %time% > game_error2.log
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" pixel_wings.py 2>> game_error2.log
echo Exit: %errorlevel% >> game_error2.log
