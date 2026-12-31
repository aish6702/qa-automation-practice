@echo off
pytest --html=report_run_1.html --self-contained-html
if errorlevel 1 exit /b 1
pytest --html=report_run_2.html --self-contained-html
