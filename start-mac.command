#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

echo "=== Deus Local AI Starter (macOS) ==="

check_url() {
  curl -sf --max-time 2 "$1" >/dev/null 2>&1
}

if check_url "http://127.0.0.1:11434/api/tags"; then
  echo "[OK] Existing Ollama detected on :11434"
elif check_url "http://127.0.0.1:8000/v1/models"; then
  echo "[OK] Existing oMLX detected on :8000"
elif check_url "http://127.0.0.1:1234/v1/models"; then
  echo "[OK] Existing LM Studio detected on :1234"
else
  if ! command -v ollama >/dev/null 2>&1; then
    echo "[INFO] No local AI detected. Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
  fi
  echo "[INFO] Starting Ollama server..."
  (ollama serve >/dev/null 2>&1 &)
  sleep 3
  echo "[INFO] Checking for default free model (llama3.2:3b)..."
  if ! ollama list 2>/dev/null | grep -q "llama3.2"; then
    ollama pull llama3.2:3b
  fi
fi

echo "[OK] Starting local web chat UI at http://127.0.0.1:8787 ..."
(sleep 1 && open "http://127.0.0.1:8787") &
python3 server.py
