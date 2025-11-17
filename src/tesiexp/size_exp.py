import os

import torch
from torchvision.models import mobilenet_v3_large, MobileNet_V3_Large_Weights

weights = MobileNet_V3_Large_Weights.IMAGENET1K_V2
model = mobilenet_v3_large(weights = weights)
model.eval()

torch.save(model.state_dict(), "model_weights.pth")

model_size = os.path.getsize('model_weights.pth')
print(f"Model size is: {model_size} bytes")

# vediamo se la dimensione cambia trasformando il modello nel formato executorch

