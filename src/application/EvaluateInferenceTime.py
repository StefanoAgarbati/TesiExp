class EvaluateInferenceTime:

    def __init__(self, model, model_name, input_shape, batch_size, metrics_service, results_service):
        self.metric_service = metrics_service
        self.results_service = results_service
        self.model = model
        self.model_name = model_name
        self.input_shape = input_shape
        self.batch_size = batch_size
    
    def execute(self):
        result = self.metric_service.compute_inference_time(self.model, self.input_shape, self.batch_size)
        self.results_service.add_result(self.model_name, result)