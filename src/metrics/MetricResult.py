class MetricResult:

    def __init__(self, metric_name, metric_result):
        self.metric_name = metric_name
        self.metric_result = metric_result

    def get_metric_name(self):
        return self.metric_name
    
    def get_metric_result(self):
        return self.metric_result
