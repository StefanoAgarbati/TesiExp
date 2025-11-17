from utils.Utils import Utils

class MakeModelAppConfig:

    def __init__(self, pathname='src/application/make_model_config.json'):
        data = self.load_json(pathname)
        self.model = data['model']
        self.pathname = data['pathname']
        self.platform = data['platform']
        self.weights_type = data['weights_type']
        self.model_name = data['model_name']
        self.results_type = data['results_type']
        self.input_shape = data['input_shape']
        self.batch_size = data['batch_size']
        print("app config loaded from json")
    
    def get_input_shape(self):
        return tuple(self.input_shape)
    
    def get_batch_size(self):
        return self.batch_size
    
    def get_results_type(self):
        return self.results_type
    
    def get_weights_type(self):
        return self.weights_type
    
    def get_platform(self):
        return self.platform
    
    def get_model(self):
        return self.model
    
    def get_model_name(self):
        return self.model_name
    
    def get_pathname(self):
        return self.pathname
    
    def load_json(self, path):
        return Utils.load_json(path)
    