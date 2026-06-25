# SQLite Editor Patch für BrandHunter

## 1. Dateien kopieren

Kopiere alle Dateien aus diesem Patch in dein Repo:

```text
C:\Projekte\Brandhunter
```

Vorhandene Dateien überschreiben, besonders:

```text
backend/app/frontend.py
```

## 2. routes.py anpassen

Öffne:

```text
backend/app/api/routes.py
```

Oben ergänzen:

```python
from app.api.db_routes import router as db_router
```

Direkt nach:

```python
router = APIRouter()
```

einfügen:

```python
router.include_router(db_router)
```

## 3. main.py anpassen

Öffne:

```text
backend/app/main.py
```

Oben ergänzen:

```python
from app.services.database import init_db
```

Unter `app.include_router(...)` ergänzen:

```python
@app.on_event("startup")
def startup_init_db():
    init_db()
```

## 4. Docker neu starten

```powershell
docker compose down
docker compose up --build
```

## 5. Browser

```text
http://localhost:8000
```

Dort hast du jetzt einen einfachen Word Editor.

## 6. Commit

```powershell
git add .
git commit -m "Add SQLite semantic word database"
git push
```
