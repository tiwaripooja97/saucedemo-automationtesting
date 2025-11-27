@echo off
REM Headless default = 1. Set HEADLESS=0 to see browser.
set HEADLESS=%HEADLESS:~0,1%
if "%HEADLESS%"=="" set HEADLESS=1
mkdir outputs 2>nul
mkdir outputs\screenshots 2>nul
mkdir outputs\data 2>nul
for /f "tokens=1-3 delims=/: " %%a in ("%date%") do set TODAY=%%c%%a%%b
set REPORT=outputs\report_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%T%TIME:~0,2%%TIME:~3,2%%TIME:~6,2%.html
pytest -m "smoke or negative or data_extract" --html=%REPORT% --self-contained-html -n 1
echo Report created: %REPORT%