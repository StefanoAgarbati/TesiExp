from abc import ABC, abstractmethod

class Metric(ABC):

    def __init__(self, name):
        super().__init__()
        self.name = name
    
    @abstractmethod
    def update(self, **kvargs):
        pass

    @abstractmethod
    def compute(self, **kvargs):
        pass

    def get_name(self):
        return self.name