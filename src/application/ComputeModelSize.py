class ComputeModelSize:

    def __init__(self, model_name, pathname, metrics_service, results_service):
        self.model_name = model_name
        self.pathname = pathname
        self.metrics_service = metrics_service
        self.results_service = results_service

    def execute(self):
        metric_result = self.metrics_service.compute_model_size(self.pathname)
        self.results_service.add_result(self.model_name, metric_result)
