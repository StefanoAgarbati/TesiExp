from metrics.Metric import Metric
from metrics.MetricResult import MetricResult


class InferenceTimeMetric(Metric):

    def __init__(self):
        super().__init__('inference_time')
        self.inferences_number = 0
        self.total_time = 0
    
    def update(self, **kvargs):
        inferences = kvargs['batch_size']
        inference_time = kvargs['time']
        self.inferences_number += inferences
        self.total_time += inference_time

    def compute(self, **kvargs):
        inference_time = self.total_time / self.inferences_number
        return MetricResult(self.name, inference_time)

"""def rapid_test():
    metric = InferenceTimeMetric()
    metric.update(time=2, batch_size=10)
    metric.update(time=3, batch_size=20)

    print(f"inferences = {metric.inferences_number}")
    print(f"time = {metric.total_time}")
    result = metric.compute()
    print(f"{result.get_metric_name()} = {result.get_metric_result()}")

rapid_test()"""