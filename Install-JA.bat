@echo off
REM Japanese UI installer (pure ASCII). Same as the Chinese installer with --lang ja.
cd /d "%~dp0"
"%~dp0ZBCollisionInstaller.exe" --lang ja %*
