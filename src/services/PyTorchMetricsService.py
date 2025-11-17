from metrics.AccuracyTorchMetrics import AccuracyTorchMetrics
from metrics.Evaluator import Evaluator
from metrics.PyTorchInferenceTimeEvaluator import PyTorchInferenceTimeEvaluator
from services.MetricsService import MetricsService


class PyTorchMetricsService(MetricsService):

    def compute_inference_time(self, model, input_shape, batch_size):
        inference_evaluator = PyTorchInferenceTimeEvaluator(model, input_shape, batch_size)
        result = inference_evaluator.run()
        return result

    def compute_accuracy(self, model, dataloader, num_classes):
        evaluator = Evaluator(model, dataloader)
        metric = AccuracyTorchMetrics(num_classes)
        evaluator.add_metric(metric)
        result = evaluator.run()
        return result[0]

    
