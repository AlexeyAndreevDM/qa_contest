from __future__ import annotations

import time
import uuid
from datetime import datetime

import allure


def assert_item_shape(item: dict) -> None:
    assert isinstance(item.get("id"), str) and item["id"], "Поле id должно быть непустой строкой"
    assert isinstance(item.get("sellerId"), int), "Поле sellerId должно быть int"
    assert isinstance(item.get("name"), str) and item["name"], "Поле name должно быть строкой"
    assert isinstance(item.get("price"), int), "Поле price должно быть int"

    statistics = item.get("statistics")
    assert isinstance(statistics, dict), "Поле statistics должно быть объектом"
    for key in ("likes", "viewCount", "contacts"):
        assert key in statistics, f"В statistics отсутствует ключ {key}"
        assert isinstance(statistics[key], int), f"statistics.{key} должен быть int"

    assert isinstance(item.get("createdAt"), str), "Поле createdAt должно быть строкой"
    datetime.fromisoformat(item["createdAt"].replace("Z", "+00:00"))


@allure.title("Создание объявления: успешный сценарий")
@allure.description("Проверка 200 и схемы ответа при корректном payload")
def test_create_item_success(api_client, valid_payload):
    response = api_client.create_item(valid_payload)

    assert response.status_code == 200, response.text
    body = response.json()
    assert_item_shape(body)
    assert body["sellerId"] == valid_payload["sellerID"]
    assert body["name"] == valid_payload["name"]
    assert body["price"] == valid_payload["price"]


@allure.title("E2E: create -> get by id -> get by seller -> get statistic")
def test_e2e_create_and_get_item(api_client, valid_payload):
    create_response = api_client.create_item(valid_payload)
    assert create_response.status_code == 200, create_response.text
    created_item = create_response.json()
    item_id = created_item["id"]

    get_by_id_response = api_client.get_item_by_id(item_id)
    assert get_by_id_response.status_code == 200, get_by_id_response.text
    items = get_by_id_response.json()
    assert isinstance(items, list) and items, "Ожидается непустой список объявлений"
    found_by_id = next((item for item in items if item.get("id") == item_id), None)
    assert found_by_id is not None, "Созданное объявление не найдено по item id"
    assert found_by_id["sellerId"] == valid_payload["sellerID"]

    get_by_seller_response = api_client.get_items_by_seller(valid_payload["sellerID"])
    assert get_by_seller_response.status_code == 200, get_by_seller_response.text
    seller_items = get_by_seller_response.json()
    assert isinstance(seller_items, list), "Ожидается список объявлений продавца"
    found_by_seller = next((item for item in seller_items if item.get("id") == item_id), None)
    assert found_by_seller is not None, "Созданное объявление не найдено по seller id"

    stats_response = api_client.get_statistics(item_id)
    assert stats_response.status_code == 200, stats_response.text
    stats = stats_response.json()
    assert isinstance(stats, list) and stats, "Ожидается непустой список статистики"
    stat_obj = stats[0]
    for key in ("likes", "viewCount", "contacts"):
        assert key in stat_obj, f"В статистике отсутствует {key}"
        assert isinstance(stat_obj[key], int), f"stat.{key} должен быть int"


@allure.title("Получение несуществующего объявления возвращает 404")
def test_get_nonexistent_item_by_id_returns_404(api_client):
    nonexistent_id = f"no-such-id-{uuid.uuid4().hex}"
    response = api_client.get_item_by_id(nonexistent_id)

    assert response.status_code == 404, response.text


@allure.title("Получение статистики несуществующего объявления возвращает 404")
def test_get_statistics_nonexistent_item_returns_404(api_client):
    nonexistent_id = f"no-such-id-{uuid.uuid4().hex}"
    response = api_client.get_statistics(nonexistent_id)

    assert response.status_code == 404, response.text


@allure.title("Создание объявления без обязательного поля name возвращает 400")
def test_create_item_without_name_returns_400(api_client, valid_payload):
    invalid_payload = {key: value for key, value in valid_payload.items() if key != "name"}
    response = api_client.create_item(invalid_payload)

    assert response.status_code == 400, response.text


@allure.title("Создание объявления с некорректным типом sellerID возвращает 400")
def test_create_item_with_invalid_seller_type_returns_400(api_client, valid_payload):
    invalid_payload = dict(valid_payload)
    invalid_payload["sellerID"] = "not-an-int"
    response = api_client.create_item(invalid_payload)

    assert response.status_code == 400, response.text


@allure.title("Получение объявлений по некорректному seller id возвращает 400")
def test_get_items_by_invalid_seller_id_returns_400(api_client):
    response = api_client.get_items_by_seller("invalid-seller")

    assert response.status_code == 400, response.text


@allure.title("Corner: одинаковый payload создаёт разные id")
@allure.description("Проверка отсутствия идемпотентности POST /api/1/item")
def test_create_item_same_payload_produces_unique_ids(api_client, valid_payload):
    first = api_client.create_item(valid_payload)
    second = api_client.create_item(valid_payload)

    assert first.status_code == 200, first.text
    assert second.status_code == 200, second.text

    first_id = first.json()["id"]
    second_id = second.json()["id"]
    assert first_id != second_id, "Ожидаются разные id для двух POST с одинаковым payload"


@allure.title("Нефункционально: ответ на создание объявления укладывается в бюджет времени")
def test_create_item_response_time(api_client, valid_payload, response_time_budget_seconds):
    started_at = time.perf_counter()
    response = api_client.create_item(valid_payload)
    elapsed = time.perf_counter() - started_at

    assert response.status_code == 200, response.text
    assert elapsed < response_time_budget_seconds, (
        f"Время ответа {elapsed:.3f}s превышает бюджет {response_time_budget_seconds:.3f}s"
    )
