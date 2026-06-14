@echo off
title Pixel Wings
chcp 65001 >nul 2>&1
cd /d "C:\Users\Admin\Documents\plane game"
"C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe" pixel_wings.py
if errorlevel 1 (
    echo.
    if exist crash.log (
        echo === Crash Log ===
        type crash.log
        echo =================
    )
    pause
)