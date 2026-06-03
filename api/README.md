# FastAPI ESG API

This folder contains a minimal FastAPI setup for the ESG Data Mesh platform.

## Run locally

1. cd api
2. python -m venv .venv
3. .\.venv\Scripts\Activate.ps1
4. pip install -r requirements.txt
5. uvicorn app:app --reload

## Available sample endpoints

- GET /health
- GET /emissions
- GET /emissions/scope1
- GET /emissions/scope2
- GET /emissions/scope3
