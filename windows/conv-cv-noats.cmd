@echo off
rem Lanzador Windows para conv cv noats (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0conv-cv-noats.ps1" %*
exit /b %ERRORLEVEL%
