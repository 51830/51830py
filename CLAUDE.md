# 51830py - Panduan untuk Claude Code

## Cara Menjalankan Project

Semua service berjalan di **Docker Compose**. Jangan pernah menjalankan Python langsung di local PC.

```bash
# Start aplikasi
docker compose up -d

# Start ulang dengan build (setelah ada perubahan dependensi)
docker compose up --build -d

# Restart container saja (setelah perubahan file Python, tanpa dependensi baru)
docker compose restart app

# Lihat logs
docker compose logs app -f
```

## Service & Port

| Service | Port | Deskripsi |
|---------|------|-----------|
| app | 8000 | FastAPI (uvicorn --reload) |

## Perintah Penting

### Python di Container
```bash
docker compose exec app python -c "print('hello')"
docker compose exec app python -m app.main
```

### API Testing
```bash
curl http://localhost:8000/health
```

### Testing
```bash
docker compose exec app python -m pytest
docker compose exec app python -m pytest -v
```

### Logs
```bash
docker compose logs app
docker compose logs app -f    # follow mode
```

## Struktur Folder

```
app/
├── __init__.py
├── main.py              # Entry point FastAPI
tests/
├── __init__.py
├── test_main.py         # Unit test
docs/                    # Dokumentasi
```

## Catatan Khusus

- Dependency baru: edit `requirements.txt`, lalu `docker compose up --build -d`
- Environment variables: ada di `.env` (copy dari `.env.example`)
- JANGAN install Python di local PC - semua berjalan di Docker
- Settings lokal Claude Code: copy `.claude/settings.local.json` dari project lain atau request ke user