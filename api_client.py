from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass
class ApiClient:
    base_url: str
    timeout: float = 10.0

    def __post_init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def create_item(self, payload: dict[str, Any]) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/1/item",
            json=payload,
            timeout=self.timeout,
        )

    def get_item_by_id(self, item_id: str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/api/1/item/{item_id}",
            timeout=self.timeout,
        )

    def get_items_by_seller(self, seller_id: int | str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/api/1/{seller_id}/item",
            timeout=self.timeout,
        )

    def get_statistics(self, item_id: str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/api/1/statistic/{item_id}",
            timeout=self.timeout,
        )
