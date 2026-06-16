from abc import ABC, abstractmethod

class PriorityStrategy(ABC):
    @abstractmethod
    def calculate(self) -> str: ...

class LowPriorityStrategy(PriorityStrategy):
    def calculate(self) -> str:
        return "low"

class NormalPriorityStrategy(PriorityStrategy):
    def calculate(self) -> str:
        return "normal"

class HighPriorityStrategy(PriorityStrategy):
    def calculate(self) -> str:
        return "high"

class PriorityStrategyFactory:
    @staticmethod
    def create(urgency: str) -> PriorityStrategy:
        strategies = {
            "baixa": LowPriorityStrategy(),
            "media": NormalPriorityStrategy(),
            "alta": HighPriorityStrategy(),
        }
        return strategies.get(urgency.lower(), NormalPriorityStrategy())
