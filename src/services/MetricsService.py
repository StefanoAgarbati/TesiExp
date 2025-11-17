from abc import ABC, abstractmethod
from metrics.ComputeModelSizeMetric import ComputeModelSizeMetric
from utils.Utils import Utils

class MetricsService(ABC):

    def compute_model_size(self, pathname):
        metric = ComputeModelSizeMetric()
        result = metric.compute(pathname=pathname)
        return result

    @abstractmethod
    def compute_inference_time(self, model, input_shape, batch_size):
        pass

    @abstractmethod
    def compute_accuracy(self, model, dataloader, num_classes):
        pass