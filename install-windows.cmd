@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "READER_CLI="
for %%I in (codex.exe codex.cmd) do if not defined READER_CLI set "READER_CLI=%%~$PATH:I"
if not defined READER_CLI if exist "%USERPROFILE%\.codex\plugins\.plugin-appserver\codex.exe" set "READER_CLI=%USERPROFILE%\.codex\plugins\.plugin-appserver\codex.exe"
if not defined READER_CLI (
  echo Codex CLI was not found. Install Codex or add it to PATH.
  goto failed
)
if not exist "%~dp0.agents\plugins\marketplace.json" (
  echo Extract the full archive before running the installer.
  goto failed
)
echo Adding the local Reader Tools marketplace from this folder.
pushd "%~dp0" || goto failed
call "%READER_CLI%" plugin marketplace add . --json
if errorlevel 1 goto stopped
call "%READER_CLI%" plugin add write-for-the-reader@reader-tools --json
if errorlevel 1 goto stopped
call "%READER_CLI%" plugin list --marketplace reader-tools --json
if errorlevel 1 goto stopped
popd
echo Look for "installed": true and "enabled": true above. Start a new Codex session.
if not defined READER_NO_PAUSE pause
exit /b 0

:stopped
popd
:failed
echo Installation did not finish. Check the message above and see README.md.
if not defined READER_NO_PAUSE pause
exit /b 1
