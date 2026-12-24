# ISO Controls Mapping Template (Draft / Unassessed)

| Framework | Control Area | Repo Evidence | Status |
| :--- | :--- | :--- | :--- |
| ISO/IEC 27001:2022 | Local-only network boundary | `server.py` (`127.0.0.1`) | Partial (needs formal review) |
| ISO/IEC 42001:2023 | Backend fallback & 503 gate | `server.py`, `tests/test_server.py` | Draft |
| ISO/IEC 25010 | Health & status probes | `/healthz`, `/api/status` | Partial |
| ISO/IEC 5055:2021 | Compile, tests & lint | `.github/workflows/ci.yml` | Partial |
