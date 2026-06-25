# BrandHunter AI

**Semantic brand discovery for humans who are done with pimmelige syllable generators.**

BrandHunter AI helps founders, agencies and makers discover meaningful brand names using semantics, multilingual word sources, mythology, etymology inspired concept paths and automated availability checks.

## What makes it different

Most name generators smash random syllables together until everything sounds like a pharmaceutical side effect.

BrandHunter starts with meaning:

* concepts such as orientation, trust, clarity, automation or craft
* multilingual terms from German, English, Italian, Spanish, Nordic, Greek and Celtic sources
* mythology inspired terms and symbols
* domain checks via RDAP and DNS fallback
* research links for DPMA, EUIPO, Google, GitHub, LinkedIn and Handelsregister
* heuristic jury with phone test, beer test, troll test and pharma filter
* FastAPI backend
* lightweight web frontend
* CSV export
* plugin friendly architecture

## Quickstart with Docker

```bash
docker compose up --build
```

Then open:

```text
http://localhost:8000
```

API docs:

```text
http://localhost:8000/docs
```

## Local development

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Example API request

```bash
curl -X POST http://localhost:8000/api/hunt ^
  -H "Content-Type: application/json" ^
  -d "{\"concepts\":[\"orientation\",\"trust\"],\"max_candidates\":50}"
```

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Legal note

BrandHunter AI is **not legal advice** and does not replace a trademark lawyer. It is a research and prefiltering tool.
