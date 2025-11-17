from abc import ABC, abstractmethod
from metrics.InferenceTimeMetric import InferenceTimeMetric
from utils.Utils import Utils

class InferenceTimeEvaluator(ABC):

    def __init__(self, model, input_shape, batch_size):
        self.metric = InferenceTimeMetric()
        self.model = model
        self.input_shape = input_shape
        self.batch_size = batch_size
        self.iterations = 100

    def run(self):
        for i in range(self.iterations):
            input_batch = self.create_input_batch(self.input_shape, self.batch_size)
            start_time = self.get_current_time()
            out = self.model.forward_no_grad(input_batch)
            end_time = self.get_current_time()
            self.update_metric(start_time, end_time, self.batch_size)
        result = self.compute_inference_time()
        return result

    def compute_inference_time(self):
        return self.metric.compute()
    
    def update_metric(self, start_time, end_time, batch_size):
        inference_time = end_time - start_time
        self.metric.update(time=inference_time, batch_size=self.batch_size)
    
    def get_current_time(self):
        return Utils.get_current_time()
    
    @abstractmethod
    def create_input_batch(self, input_shape, batch_size):
        pass

        



    