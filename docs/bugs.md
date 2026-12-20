# BUG-1: сервер отдаёт 200 вместо 400/422 по спеке

- **Environment:** Windows 10, Docker-image: swaggerapi/petstore3:latest, image id: 97e5aa178dd4, способ запуска: Docker Desktop, URL: http://localhost:8080/api/v3, дата прогона 20.12.2026
- **Severity:** Medium - обязательные поля игнорируются, блокирующего влияния на другие функции не выявлено
- **Preconditions:** контейнер запущен, тестовая среда чистая
- **Steps to reproduce:**
  1. отправить POST /pet, где пропущено обязательное поле "name"
  ```json
  { "id": 123456789, "photoUrls": ["url"], "status": "sold" }
  ```
  2. зафиксировать HTTP-статус и тело ответа
  3. повторить POST /pet с уникальным ID, пропускаем поле "photoUrls"
  ```json 
  { "id": 123456790, "name": "koshak", "status": "sold" }
  ```
  4. зафиксировать HTTP-статус и тело ответа
- **Expected result:** по спеке — 400/422, openapi.json -> paths./pet.post.responses, openapi.json -> components.schemas.Pet.required=["name", "photoUrls"]
- **Actual result:** 200, тела ответа: 
```json
{"id":123456789,"photoUrls":["url"],"tags":[],"status":"sold"}
``` 
```json 
{"id":123456790,"name":"koshak","photoUrls":[],"tags":[],"status":"sold"}
```
- **Attachments:**
Воспроизведение (Python, среда: локальный контейнер petstore)
1) ```powershell
    python -c "import requests; r=requests.post('http://localhost:8080/api/v3/pet', json={'id': 123456789, 'photoUrls': ['url'], 'status': 'sold'}, timeout=5); print(r.status_code); print(r.text)"   
   ```
2) ```powershell
    python -c "import requests; r=requests.post('http://localhost:8080/api/v3/pet', json={'id': 123456790, 'name': 'koshak', 'status': 'sold' }, timeout=5); print(r.status_code); print(r.text)"   
   ```
Ответ на первый шаг
1) ```response
    200
    {"id":123456789,"photoUrls":["url"],"tags":[],"status":"sold"}
   ```
Ответ на второй шаг
2) ```response
    200
    {"id":123456790,"name":"koshak","photoUrls":[],"tags":[],"status":"sold"}
   ```
Уборка:
1) ```powershell
    curl.exe -sL -X DELETE "http://localhost:8080/api/v3/pet/123456789" 
   ```
2) ```powershell
    curl.exe -sL -X DELETE "http://localhost:8080/api/v3/pet/123456790" 
   ```
Вывод в pytest
```pytest_response
>           assert post_resp.status_code in (400, 422)
E           assert 200 in (400, 422)
E            +  where 200 = <Response [200]>.status_code
```

# BUG-2: сервер отдаёт 200 вместо 400/422 по спеке

- **Environment:** Windows 10, Docker-image: swaggerapi/petstore3:latest, image id: 97e5aa178dd4, способ запуска: Docker Desktop, URL: http://localhost:8080/api/v3, дата прогона 20.12.2026
- **Severity:** Medium - ввод статуса вне заготовленного перечисления=>запись становится не доступна для поиска по статусу, но всё ещё доступна по ID
- **Preconditions:** контейнер запущен, тестовая среда чистая
- **Steps to reproduce:**
  1. отправить POST /pet, где поле status вне заготовленного enum
  ```json
  {"id": 123456789, "name": "koshak", "photoUrls": ["url"], "status": "zombie"}
  ```
  2. зафиксировать HTTP-статус и тело ответа
- **Expected result:** по спеке — 400/422, openapi.json -> paths./pet.post.responses, openapi.json -> components.schemas.Pet.properties.status.enum=["available", "pending", "sold"]
- **Actual result:** 200, тело ответа: 
```json
{"id":123456789,"name":"koshak","photoUrls":["url"],"tags":[],"status":"zombie"}
```
- **Attachments:**
Воспроизведение (Python, среда: локальный контейнер petstore):
```powershell
python -c "import requests; r=requests.post('http://localhost:8080/api/v3/pet', json={'id': 123456789, 'name': 'koshak', 'photoUrls': ['url'], 'status': 'zombie'}, timeout=5); print(r.status_code); print(r.text)"
```
Ответ:
```response
200
{"id":123456789,"name":"koshak","photoUrls":["url"],"tags":[],"status":"zombie"}
```
Уборка:
```powershell
curl.exe -sL -X DELETE "http://localhost:8080/api/v3/pet/123456789"
```
Вывод в pytest
```pytest_response
>           assert post_resp.status_code in (400, 422)
E           assert 200 in (400, 422)
E            +  where 200 = <Response [200]>.status_code
```

# BUG-3: сервер отдаёт 500 вместо 200 по спеке

- **Environment:** Windows 10, Docker-image: swaggerapi/petstore3:latest, image id: 97e5aa178dd4, способ запуска: Docker Desktop, URL: http://localhost:8080/api/v3, дата прогона 20.12.2026
- **Severity:** High - по умолчанию, internal server error
- **Preconditions:** контейнер запущен, тестовая среда чистая
- **Steps to reproduce:**
  1. отправить POST /pet без ID
  ```json
  {"name": "koshak", "photoUrls": ["url"], "status": "available"}
  ```
  2. зафиксировать HTTP-статус и тело ответа
- **Expected result:** по спеке 200, openapi.json -> paths./pet.post.responses - 500 в responses не объявлен, openapi.json -> components.schemas.Pet.required - id в списке отсутствует=>200
- **Actual result:** 500
```json
{"code":500,"message":"There was an error processing your request. It has been logged (ID: 88675591b10e9569)"}
```
- **Attachments:**
Воспроизведение (Python, среда: локальный контейнер petstore)
```powershell
python -c "import requests; r=requests.post('http://localhost:8080/api/v3/pet', json={'name': 'koshak', 'photoUrls': ['url'], 'status': 'available'}, timeout=5); print(r.status_code); print(r.text)"
```
Ответ:
```response
500
{"code":500,"message":"There was an error processing your request. It has been logged (ID: 88675591b10e9569)"}
```
Питомец не создан, уборка не нужна
Вывод в pytest
```pytest_response
>           assert resp.status_code == 200
E           assert 500 == 200
E            +  where 500 = <Response [500]>.status_code
```