from torchmetrics.classification import MulticlassAccuracy

from metrics.Metric import Metric
from metrics.MetricResult import MetricResult

class AccuracyTorchMetrics(Metric):

    def __init__(self, num_classes):
        super().__init__('accuracy')
        self.metric = MulticlassAccuracy(num_classes=num_classes)

    def update(self, **kvargs):
        self.update_metric(kvargs['y_pred'], kvargs['y_target'])

    def compute(self, **kvargs):
        return self.compute_metric()

    def compute_metric(self):
        result = self.metric.compute()
        return MetricResult(self.get_name(), result.item())
    
    def update_metric(self, y_pred, y_target):
        self.metric.update(y_pred, y_target)
    

"""def test():
    import torch
    m = AccuracyTorchMetrics(10)
    res = m.metric(torch.tensor([1,2,3]), torch.tensor([2,4,3]))
    print(res.item())
    
test()"""