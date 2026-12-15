@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 coco-cctv-scanner.py
) else (
  python coco-cctv-scanner.py
)
pause
