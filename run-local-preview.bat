@echo off
title BINASH IMPEX - Local Preview Server
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo Python 3 was not found. Install Python and ensure "python" is on PATH.
  pause
  exit /b 1
)

python preview.py
if errorlevel 1 (
  echo The preview server could not start.
  pause
  exit /b 1
)
