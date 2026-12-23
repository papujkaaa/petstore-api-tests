# Petstore API Tests

Автотесты для локального Swagger Petstore V3 (Docker): позитивные и негативные сценарии, написанные по OpenAPI-спеке (`/api/v3/openapi.json`)

## Структура

- `test_pets.py` - позитивные тесты (7)
- `test_pets_negative.py` - негативные тесты: 8 функций, 12 прогонов, 3 подтверждённых дефекта помечены `xfail`
- `test_ui_smoke.py` - позитивные тесты UI swagger (5)
- `docs/bugs.md` - баг-репорты
- `docs/setup.sql`, `docs/queries.sql`, `docs/queries_output.txt` - практика SQL
- `docker-compose.yml` - окружение: petstore + PostgreSQL

## Требования:

- Docker Desktop (Compose V2)
- Python 3.10+

## Как запустить:

```powershell
python -m venv .venv 
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
docker compose up -d
python -m pytest test_pets.py -v
python -m pytest test_pets_negative.py -v
python -m pytest test_ui_smoke.py -v
```

## Результаты:

1. `test_pets.py` - 7/7 passed
2. `test_pets_negative.py` - 8 passed, 4 xfailed (12 всего)
3. `test_ui_smoke.py` - 5/5 passed

## Известные баги

Три бага контракта API зафиксированы в [docs/bugs.md](docs/bugs.md):
- **BUG-1 (Medium)** - принимает запрос без обязательных по спеке полей: возврат 200 вместо 400/422
- **BUG-2 (Medium)** - принимает запрос с `status` вне enum: возврат 200 вместо 400/422
- **BUG-3 (High)** - принимает запрос без `id`, internal server error: возврат 500 вместо 200

Все 3 теста помечены `@pytest.mark.xfail` и будут переходить в `xpass` после исправления