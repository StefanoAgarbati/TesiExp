from abc import ABC, abstractmethod
from model.PytorchModel import PytorchModel
from executorch.exir import to_edge_transform_and_lower
import torch
from utils.Utils import Utils

class ConvertModel:

    def __init__(self):
        self.config = self.create_config('src/application/conver_model_config.json')
        
    def execute(self):
        pass

    def create_config(path):
        data = Utils.load_json(path)
        return data

class ModelConverter(ABC):
    
    @abstractmethod
    def convert_model(self):
        pass

class ExecutorchConverter:

    def __init__(self, input_shape, partitioner):
        self.partitioner = partitioner
        self.input_shape = input_shape

    def convert_model(self):
        sample_input = torch.rand(self.input_shape)
        executorch_model = to_edge_transform_and_lower(
            torch.export.export(model, sample_input),
            partitioner=[self.partitioner]
        )
