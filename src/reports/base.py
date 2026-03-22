from abc import ABC, abstractmethod
from typing import Any


class BaseReport(ABC):
    slug: str

    @abstractmethod
    def calculate(self, data: list[dict[str, str]]) -> list[tuple[str, Any]]:
        raise NotImplementedError
