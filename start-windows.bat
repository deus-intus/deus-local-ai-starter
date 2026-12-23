@echo off
setlocal
cd /d "%~dp0"
echo === Deus Local AI Starter (Windows) ===

curl -sf --max-time 2 http://127.0.0.1:11434/api/tags >nul 2>&1 && (
  echo [OK] Existing Ollama detected on :11434
  goto :launch
)
curl -sf --max-time 2 http://127.0.0.1:1234/v1/models >nul 2>&1 && (
  echo [OK] Existing LM Studio detected on :1234
  goto :launch
)

where ollama >nul 2>&1
if errorlevel 1 (
  echo [INFO] Installing Ollama...
  powershell -NoProfile -Command "irm https://ollama.com/install.ps1 | iex"
)

start "" /B ollama serve >nul 2>&1
timeout /t 3 /nobreak >nul
ollama pull llama3.2:3b

:launch
start "" http://127.0.0.1:8787
python server.py
