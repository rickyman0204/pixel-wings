$desktop = [Environment]::GetFolderPath('Desktop')
$shell = New-Object -ComObject WScript.Shell
$sc = $shell.CreateShortcut("$desktop\像素之翼.lnk")
$sc.TargetPath = "C:\Users\Admin\Documents\plane game\像素之翼.bat"
$sc.WorkingDirectory = "C:\Users\Admin\Documents\plane game"
$sc.Description = "像素之翼 - 像素射击游戏"
$sc.Save()
Write-Host "快捷方式已创建到桌面！"
Read-Host "按回车关闭"