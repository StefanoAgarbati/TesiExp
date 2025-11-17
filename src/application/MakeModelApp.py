from application.EvaluateInferenceTime import EvaluateInferenceTime
from application.MakeModelAppConfig import MakeModelAppConfig
from services.ServiceFactory import ServiceFactory

class MakeModelApp:

    def __init__(self):
        self.config = MakeModelAppConfig()
        self.model_service = ServiceFactory.create_model_service(self.config.get_platform())
        self.metrics_service = ServiceFactory.create_metrics_service(self.config.get_platform())
        self.results_service = ServiceFactory.create_results_service(self.config.get_results_type())
        self.model = self.model_service.create_model(self.config.get_model(), self.config.get_weights_type())
        self.inference_time_evaluation = EvaluateInferenceTime(self.model, self.config.get_model_name(),
                                                               self.config.get_input_shape(), self.config.get_batch_size(),
                                                               self.metrics_service, self.results_service)
        
    def execute(self):
        print(f"MakeModelAPP - execute() - weights_type = {self.config.get_weights_type()}")
        self.model_service.save_model(self.model, self.config.get_pathname())
        result = self.metrics_service.compute_model_size(self.config.get_pathname())
        self.results_service.add_result(self.config.get_model_name(), result)
        self.inference_time_evaluation.execute()


    
        
    


    