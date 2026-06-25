# SQLite Semantic Database

BrandHunter nutzt zunächst SQLite als semantische Wissensbasis.

## Tabellen

* words
* meanings
* categories
* word_categories
* emotions
* word_emotions
* relations
* sources
* word_sources
* blacklist

## API

Init:

```bash
curl -X POST http://localhost:8000/api/db/init
```

Seed:

```bash
curl -X POST http://localhost:8000/api/db/seed
```

List words:

```bash
curl http://localhost:8000/api/words
```
