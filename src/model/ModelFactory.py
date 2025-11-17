from abc import ABC, abstractmethod

class ModelFactory(ABC):

    @abstractmethod
    def create_model(self, name, weights_type):
        pass

    @abstractmethod
    def load_model(self, model_name, pathname):
        pass