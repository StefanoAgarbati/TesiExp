from application.AppConfig import AppConfig
from data.DataloaderFactory import DataloaderFactory
from services.ServiceFactory import ServiceFactory


class EvaluateAccuracy:

    def __init__(self):
        self.config = self.create_config()
        self.metrics_service = self.create_metrics_service(self.config)
        self.model_service = self.create_model_service(self.config)
        self.results_service = self.create_results_service(self.config)
        self.dataloader = self.create_dataloader(self.config)
        self.model = self.create_model(self.config)

    def execute(self):
        result = self.metrics_service.compute_accuracy(self.model, self.dataloader, self.config['num_classes'])
        self.results_service.add_result(self.config['model_name'], result)

    def create_config(self):
        app_config = AppConfig()
        return app_config.get_data()

    def create_model(self, config):
        return self.model_service.load_model(config['model'], config['pathname'])
    
    def create_results_service(self, config):
        return ServiceFactory.create_results_service(config['results_type'])
    
    def create_model_service(self, config):
        return ServiceFactory.create_model_service(config['platform'])
    
    def create_metrics_service(self, config):
        return ServiceFactory.create_metrics_service(config['platform'])
    
    def create_dataloader(self, config):
        return DataloaderFactory.create_dataloader(config['platform'], config['dataset_name'], config['dataset_path'], config['batch_size'], False)
    