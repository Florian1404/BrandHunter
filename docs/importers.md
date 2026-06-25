# Importers

Version 0.3 adds a simple importer layer.

## API

```bash
curl -X POST http://localhost:8000/api/import/wiktionary-simple \
  -H "Content-Type: application/json" \
  -d "{\"language\":\"en\",\"limit\":500}"
```

## Import from file

Inside Docker the file must be visible to the container.

For local development without Docker you can pass:

```json
{
  "source_url": "scripts/sample_words.tsv",
  "language": "latin",
  "limit": 100
}
```

## Supported simple formats

```text
word
word;meaning
word,meaning
word<TAB>meaning
```

## Next steps

This is intentionally not a full Wiktionary dump parser yet.  
The next version should add:

* Wiktionary dump reader
* language specific filters
* part of speech extraction
* etymology extraction
* license metadata
* importer job status
