
from MakeModelAppConfig import MakeModelAppConfig


def test():
        conf = MakeModelAppConfig()
        print(f"platform is: {conf.get_model_name()}")
    
test()