import os
import json
import time

class Utils:

    @staticmethod
    def get_current_time():
        return time.time()

    @staticmethod
    def get_model_name_from_path(path):
        return Utils.get_filename_from_path(path)
    
    @staticmethod
    def get_filename_from_path(path):
        filename = os.path.split(path)[1].split(".")[0]
        return filename
    
    @staticmethod
    def get_file_size(path):
        size = os.path.getsize(path)
        return size
    
    @staticmethod
    def load_json(pathname):
        return json.load(open(pathname))