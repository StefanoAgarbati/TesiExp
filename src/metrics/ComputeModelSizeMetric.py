from metrics.Metric import Metric
from metrics.MetricResult import MetricResult
from utils.Utils import Utils

class ComputeModelSizeMetric(Metric):

    def __init__(self):
        super().__init__('size')
    
    def update(self, **kvargs):
        raise NotImplementedError

    def compute(self, **kvargs):
        size = Utils.get_file_size(kvargs['pathname'])
        return MetricResult(self.get_name(), size)

    