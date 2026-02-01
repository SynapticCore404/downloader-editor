from __future__ import annotations

import time
from typing import Any, Optional


class TTLCache:
    def __init__(self, default_ttl: int = 3600) -> None:
        self._ttl = default_ttl
        self._data: dict[str, tuple[Any, float]] = {}

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        t = ttl if ttl is not None else self._ttl
        self._data[key] = (value, time.time() + max(0, t))

    def get(self, key: str, default: Any = None) -> Any:
        item = self._data.get(key)
        if not item:
            return default
        value, exp = item
        if exp and time.time() > exp:
            self._data.pop(key, None)
            return default
        return value

    def delete(self, key: str) -> None:
        self._data.pop(key, None)
