# BrandHunter AI

Semantic brand discovery for founders, agencies and makers.

BrandHunter AI helps you discover meaningful brand names using semantics, multilingual word sources, mythology, domain checks and a troll resistant naming jury.

## Features

* FastAPI backend
* SQLite semantic word database
* Web based word editor
* Semantic search
* Brand candidate generator
* Domain checks via RDAP and DNS fallback
* Research links for DPMA, EUIPO, Google, GitHub, LinkedIn and Handelsregister
* Beer test, phone test, troll test and pharma filter
* Docker setup
* CSV export

## Quickstart

```bash
docker compose up --build
```

Open:

```text
http://localhost:8000
```

API docs:

```text
http://localhost:8000/docs
```

## First steps

1. Open the web UI.
2. Click **Init and seed DB**.
3. Search words like `orientation`, `trust`, `bridge` or `star`.
4. Add your own semantic terms.
5. Run the Brand Hunt.

## Git

```bash
git add .
git commit -m "Release v0.2.0 sqlite semantic database"
git push
```

## Legal note

BrandHunter AI is not legal advice and does not replace a trademark lawyer.
