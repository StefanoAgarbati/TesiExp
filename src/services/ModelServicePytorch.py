from model.ModelFactoryFactory import ModelFactoryFactory
from services.ModelService import ModelService

class ModelServicePytorch(ModelService):
    

    def create_model(self, model_name, weights_type):
        factory = ModelFactoryFactory.create_factory('pytorch')
        model = factory.create_model(model_name, weights_type)
        print(f"ModelServicePytorch - model created: {model}")
        return model
    
    def save_model(self, model, pathname):
        model.save(pathname)
        print("ModelServicePytorch - model saved")

    def load_model(self, model_name, pathname):
       factory = ModelFactoryFactory.create_factory('pytorch')
       model = factory.load_model(model_name, pathname)
       return model
    
"""def test():
    service = ModelServicePytorch()
    model =service.load_model('mobilenetv3_large', 'mobilenetv3_large_base.pth')
    print(model)

test()"""
    