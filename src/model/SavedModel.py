from utils.Utils import Utils

class SavedModel:

    def __init__(self, model_name, model_path):
        self.name = model_name
        self.path = model_path
    
    def get_name(self):
        return self.name
    
    def get_path(self):
        return self.path
    
    def get_model_size(self):
        return Utils.get_file_size(self.get_path())