from model.Model import Model
from model.SavedModel import SavedModel
import torch

class PyTorchModel(Model):

    def __init__(self, model_name, a_module):
        super().__init__(model_name)
        self.model = a_module
        self.model.eval()
        print(f"PyTorchModelInit - {a_module}")

    def save(self, path):
        torch.save(self.model.state_dict(), path)
        return SavedModel(self.get_name(), path)

    def forward(self, input):
        return self.model(input)

    def predict(self, input):
        outputs = self.forward_no_grad(input)
        probabilities = outputs.softmax(dim=1)
        predictions = probabilities.argmax(dim=1)
        return predictions

    def forward_no_grad(self, input):
        with torch.no_grad():
            out = self.model(input)
            return out

    def load_state(self, state_dict):
        self.model.load_state_dict(state_dict)
        self.model.eval()

    