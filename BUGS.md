# BUGS

## BUG-API-01 — недоступность стенда API (таймауты)

- Краткое описание:
	- При запуске автотестов запросы к `https://qa-internship.avito.com` периодически завершаются по таймауту (`ReadTimeout`, TLS handshake timeout).

- Шаги воспроизведения:
	1. Запустить `pytest` в проекте.
	2. Дождаться выполнения любого теста, отправляющего запрос к `POST /api/1/item` или `GET /api/1/{sellerID}/item`.

- Фактический результат:
	- Запросы периодически не получают ответ в пределах `10s`.
	- Тесты падают с `requests.exceptions.ReadTimeout` / `urllib3.exceptions.ReadTimeoutError`.

- Ожидаемый результат:
	- API стабильно отвечает в разумный SLA, тесты не падают из-за таймаутов сети.

- Серьёзность:
	- Major (P1) — блокирует стабильный прогон автотестов.

- Окружение:
	- macOS
	- Python 3.11
	- `requests==2.32.3`, `pytest==8.3.5`
	- Host: `https://qa-internship.avito.com`

Если перейти по ссылке на хост вручную:
![alt text](image-1.png)