from model import ModelFactoryFactory


class CreateModelUseCase:

    def __init__(self, factory_type, model_name, weights_type):
        self.factory = ModelFactoryFactory.create_factory(factory_type)
        self.model = self.factory.create_model(model_name, weights_type)
    
    def execute(self):
        return self.model
