from model.ModelFactory import ModelFactory
from model.PyTorchModelWeightsFactory import PyTorchModelWeightsFactory
from model.ModelType import ModelType 
from model.PytorchModel import PyTorchModel
from torchvision.models import resnet18
from torchvision.models import mobilenet_v3_large
import torch

class PyTorchModelFactory(ModelFactory):

    def create_model(self, name, weights_type):
        model = None
        weights = PyTorchModelWeightsFactory.create_weights(weights_type)
        print(f"PytorchModelFactory - create_model - weights = {weights}")
        match name:
            case ModelType.ResNet18:
                model = PyTorchModel(name, resnet18(weights=weights))
            case ModelType.MobileNetV3_Large:
                model = PyTorchModel(name, mobilenet_v3_large(weights=weights))
                print(f"create_model in pytorchmodelfactory {model}")
        
        return model

    def load_model(self, model_name, pathname):
        model = self.create_model(model_name, 'No_Weights')
        model.load_state(torch.load(pathname, weights_only=True))
        return model

    
    