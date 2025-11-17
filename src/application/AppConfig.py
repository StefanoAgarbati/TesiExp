from utils.Utils import Utils


class AppConfig:
    def __init__(self, pathname='src/application/app_config.json'):
        self.data = self.load_json(pathname)
        print("app config loaded from json")
    
    def load_json(self, path):
        return Utils.load_json(path)
    
    def get_data(self):
        return self.data