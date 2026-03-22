from abc import ABC, abstractmethod

class BaseReport(ABC):
    slug: str

    @abstractmethod
    def calculate(self, data: dict[str, list[float]]) -> list[tuple[str, float]]:
        raise NotImplementedError