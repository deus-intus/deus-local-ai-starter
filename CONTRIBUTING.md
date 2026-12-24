# Contributing

1. Keep changes scoped to local-first execution and zero-cloud defaults.
2. Run `python3 -m py_compile server.py tests/test_server.py` and `python3 -m unittest discover -s tests -p "test_*.py" -v` before opening a PR.
3. Never commit API keys, tokens, or local machine paths.
