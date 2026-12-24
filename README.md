# Deus Local AI Starter

[![CI](https://github.com/deus-intus/deus-local-ai-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/deus-intus/deus-local-ai-starter/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/deus-intus/deus-local-ai-starter)](https://github.com/deus-intus/deus-local-ai-starter/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Zero-dependency local AI chat proxy with auto-detection for Ollama, oMLX, LM Studio, and Jan.

## Architecture & Data Flow
- Binds to `127.0.0.1:8787` by default (`server.py`).
- Probes local runtimes in order: `Ollama` (`:11434`), `oMLX` (`:8000`), `LM Studio` (`:1234`), `Jan` (`:1337`).
- No telemetry or external API calls.

## Quick Start
```bash
python3 server.py
```

## Verification & Fallback Examples
```bash
curl -s http://127.0.0.1:8787/healthz
# {"status": "ok"}

curl -s http://127.0.0.1:8787/api/status
# {"connected": false, "backend": null}

curl -s -X POST http://127.0.0.1:8787/api/chat -H "Content-Type: application/json" -d '{"messages":[{"role":"user","content":"hi"}]}'
# 503 {"error": "No local AI backend running on localhost."}
```
