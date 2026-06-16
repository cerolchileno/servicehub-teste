from abc import ABC, abstractmethod

class NotificationRepository(ABC):
    @abstractmethod
    def save(self, notification): ...
    @abstractmethod
    def list_all(self): ...
