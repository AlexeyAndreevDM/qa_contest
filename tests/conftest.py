from __future__ import annotations

import random
import time
import uuid
from typing import Any

import pytest

from tests.api_client import ApiClient


@pytest.fixture(scope="session")
def base_url() -> str:
    return "https://qa-internship.avito.com"


@pytest.fixture(scope="session")
def api_client(base_url: str) -> ApiClient:
    return ApiClient(base_url=base_url)


@pytest.fixture
def unique_seller_id() -> int:
    return random.randint(111111, 999999)


@pytest.fixture
def valid_payload(unique_seller_id: int) -> dict[str, Any]:
    unique_suffix = uuid.uuid4().hex[:8]
    return {
        "sellerID": unique_seller_id,
        "name": f"autotest-item-{unique_suffix}",
        "price": random.randint(1, 1_000_000),
        "statistics": {
            "likes": random.randint(0, 1000),
            "viewCount": random.randint(0, 100000),
            "contacts": random.randint(0, 5000),
        },
    }


@pytest.fixture
def response_time_budget_seconds() -> float:
    return 2.0


def current_timestamp_ms() -> int:
    return int(time.time() * 1000)
