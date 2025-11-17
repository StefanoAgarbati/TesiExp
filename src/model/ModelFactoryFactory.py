
from model.PyTorchModelFactory import PyTorchModelFactory


class ModelFactoryFactory():

    @staticmethod
    def create_factory(type):
        match type:
            case 'pytorch':
                return PyTorchModelFactory()
            case 'tensorflow':
                pass