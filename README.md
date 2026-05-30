# Лабораторна робота 9 - Навантажувальне тестування з використанням Locust

Навантажувальні тести для API бібліотеки з використанням [Locust](https://docs.locust.io/).

## Технології

- **Locust** — навантажувальне тестування
- **FastAPI** — API бібліотеки
- **MongoDB** — база даних
- **Redis** — кеш
- **Docker / Docker Compose** — розгортання

## Структура проєкту

```
fastapi-library-lab-9/
├── app/                  # FastAPI додаток (з лаби 7, без rate limiter)
├── tests/                # Юніт тести
├── locustfile.py         # Locust тести
├── docker-compose.yml    # Docker конфігурація
├── Dockerfile
├── requirements.txt
└── pytest.ini
```

## Що тестується

Тестується ендпоінт `GET /books/` — отримання списку книг з авторизацією.

Rate limiter вимкнений для коректного навантажувального тестування.

### Сценарій тесту (`locustfile.py`)

Кожен віртуальний користувач:
1. При старті логіниться через `POST /auth/login` і отримує JWT токен
2. З вагою 3 — робить `GET /books/`
3. З вагою 1 — робить `GET /books/?limit=5&offset=0` (пагінація)
4. Між запитами чекає 1-3 секунди (імітація реального юзера)

## Запуск

```bash
docker compose up -d --build
```

Зареєструй тестового юзера (один раз):
```powershell
Invoke-WebRequest -Uri http://localhost:8000/auth/register `
  -Method POST `
  -Headers @{"Content-Type"="application/json"} `
  -Body '{"username":"testuser2","email":"test@test.com","password":"123456"}' `
  -UseBasicParsing
```

Відкрий Locust UI: `http://localhost:8089`

Параметри запуску:
- **Number of users:** 10
- **Spawn rate:** 2
- **Host:** http://api:8000 (вже задано)

## Результати тестування

| Метрика | Значення |
|---------|----------|
| Користувачів | 10 |
| RPS | ~5 |
| Failures | 0% |
| Median response time | 4ms |
| 95th percentile | 7ms |
| Загальна кількість запитів | 688 |

### Висновок

API стабільно обробляє навантаження 10 одночасних користувачів з ~5 RPS без жодних помилок. Медіанний час відповіді 4ms свідчить про високу продуктивність ендпоінту `GET /books/`.
