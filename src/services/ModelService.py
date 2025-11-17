from abc import ABC, abstractmethod

class ModelService(ABC):

    @abstractmethod
    def create_model(self, model_name, weights_type):
        pass

    @abstractmethod
    def save_model(self, model, pathname):
        pass

    @abstractmethod
    def load_model(self, model_name, pathname):
        pass