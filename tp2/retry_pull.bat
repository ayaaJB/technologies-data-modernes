@echo off
:retry
docker pull tabulario/iceberg-rest
if errorlevel 1 (
  echo Echec, nouvelle tentative dans 5 secondes...
  timeout /t 5 >nul
  goto retry
)
echo Telechargement termine