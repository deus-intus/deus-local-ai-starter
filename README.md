# Deus Local AI Starter

A private, zero-subscription local AI chat starter kit for friends and family.

## What It Does
1. **Auto-detects existing local AI** (`Ollama` on `:11434`, `oMLX` on `:8000`, `LM Studio` on `:1234`, or `Jan` on `:1337`).
2. **If none is installed**, silently installs **Ollama** and pulls a free local model (`llama3.2:3b`, ~2 GB).
3. **Launches a clean local web chat UI** in your browser (`http://127.0.0.1:8787`) — zero cloud accounts, zero API fees, private on your computer.

## Quick Start
- **macOS:** Double-click `start-mac.command` (or run `bash start-mac.command` in Terminal).
- **Windows:** Double-click `start-windows.bat`.

## Files Included
- `start-mac.command` — One-click macOS bootstrapper & launcher
- `start-windows.bat` — One-click Windows bootstrapper & launcher
- `server.py` — Zero-dependency Python local web server + API proxy (auto-detects local AI backend)
- `index.html` — Minimalist local chat interface (no external CDNs required)
