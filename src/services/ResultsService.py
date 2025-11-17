from abc import ABC, abstractmethod


class ResultsService(ABC):
    
    def __init__(self):
        super().__init__()
    
    @abstractmethod
    def add_result(self, model_name, metric_result):
       pass
    
