from abc import ABC, abstractmethod

class Model(ABC):

    def __init__(self, model_name):
        super().__init__()
        self.name = model_name

    @abstractmethod
    def save(self, path):
        pass

    @abstractmethod
    def forward(self, input):
        pass

    @abstractmethod
    def forward_no_grad(self, input):
        pass
    
    @abstractmethod
    def predict(self, input):
        pass

    def get_name(self):
        return self.name

