# Cognitive-Topological Gradient Forecasting (CTGF)

*A Novel Predictive Framework that Forecasts Structural Gradients of the Self Rather than Events*

**Author:** Dr. Mohammad Amir Khusru Akhtar (“Shunya”)
**System Names:** CTGF (formal) · PGT (Pattern Gradient Topology, practitioner)
**Companion:** PRANA Engine (Probabilistic Resonant Action & Narrative Analyzer)

---

## What this repository contains

- **/app** — Python FastAPI backend implementing CTGF/PRANA reference model.
- **/frontend** — Minimal HTML/JS client for data entry and visualization.
- **/tests** — Pytest-based smoke tests for API and core math utilities.
- **/scripts** — Helpers to run locally.
- **Dockerfile** — Container build for reproducible deployment.

This is a **reference implementation** focused on clarity, falsifiability, and auditability.
It predicts **structural gradients** (Attractor Shift, Meaning Migration, Elasticity Window,
Rigidity Spike, Torsion Risk) rather than concrete events. It also supports a closed-loop
calibration step (PRANA) via early-signal updates.

---

## Quickstart (local)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Open the frontend in your browser (file → open): `frontend/index.html` (or host statically).

---

## Endpoints

- `POST /ctgf/ingest` — Save a weekly entry (feelings, values, micro-acts, etc.).
- `POST /ctgf/predict` — Compute CTGF forecast cards (A/M/E/R surfaces & gradients).
- `POST /ctgf/update` — Send early-signal outcomes to calibrate PRANA.
- `GET /health` — Liveness check.

See `app/models.py` for request/response schemas and `frontend/app.js` for usage.

---

## Notes

- This is a **transparent**, **non-occult**, **auditable** decision-support tool.
- All math is in `app/surfaces.py`, `app/filtering.py`, `app/encoder.py`, and `app/prana.py`.
- For an A+ journal artifact, include this repo as a **companion software** package
  and cite with your Zenodo DOI after archival.
