from metrics.InferenceTimeEvaluator import InferenceTimeEvaluator
import torch

class PyTorchInferenceTimeEvaluator(InferenceTimeEvaluator):

    def create_input_batch(self, input_shape, batch_size):
        shape = (batch_size,) + input_shape
        input_batch = torch.rand(shape)
        return input_batch
