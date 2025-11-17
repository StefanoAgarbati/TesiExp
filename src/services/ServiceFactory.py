from services.ModelServicePytorch import ModelServicePytorch
from services.PyTorchMetricsService import PyTorchMetricsService
from services.ResultsServiceJson import ResultsServiceJson


class ServiceFactory:

    @staticmethod
    def create_model_service(type):
        if type == 'pytorch':
            print("create model service pytorch")
            return ModelServicePytorch()
        if type == 'tensorflow':
            return None
        
        return None

    @staticmethod
    def create_metrics_service(type):
        if type == 'pytorch':
            return PyTorchMetricsService()
        if type == 'tensorflow':
            return None
        return None
    
    @staticmethod
    def create_results_service(type):
        if type == 'json':
            return ResultsServiceJson()