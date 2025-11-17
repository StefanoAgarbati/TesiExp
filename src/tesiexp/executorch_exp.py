import os
import torch
from torchvision.models import mobilenet_v3_large, MobileNet_V3_Large_Weights

weights = MobileNet_V3_Large_Weights.IMAGENET1K_V2
model = mobilenet_v3_large(weights = weights)
model.eval()

torch.save(model.state_dict(), "model_weights.pth")

model_size = os.path.getsize('model_weights.pth')
print(f"Model size is: {model_size} bytes")

# andiamo costruendo un input di esempio casuale per poter procedere con l'esportazione del modello
input_sample = (torch.rand(1, 3, 224, 224),)

# esportazione del modello
exported_model = torch.export.export(model, input_sample)

#importiamo il partitioner Xnnpack per CPU
from executorch.backends.xnnpack.partition.xnnpack_partitioner import XnnpackPartitioner

# istanziamo il partizionatore
partitioner = XnnpackPartitioner()

from executorch.exir import to_edge_transform_and_lower

executorch_program = to_edge_transform_and_lower(
    exported_model,
    partitioner=[partitioner]
).to_executorch()

# salviamo il programma in un file
with open("model.pte", "wb") as f:
    f.write(executorch_program.buffer)

# recuperiamo la dimensione del programma executorch
executorch_program_size = os.path.getsize("model.pte")
print(f"Executorch program size is: {executorch_program_size} bytes")

# il modello si è ridotto leggermente ma non molto 
print(f"Riduzione percentuale pari a {(1 - (executorch_program_size/model_size)) * 100}")

# il modello originale non si riduce di molto una volta convertito in un programma executorch

# stampiamo il modello per capire come è fatto
print(model)

# modifichiamo l'ultimo strato del modello, quello che classifica. Si tratta di uno strato lineare con in_features=1280
# e out_features=1000. Dobbiamo cambiarlo con uno che abbia solo 10 uscite anziché 1000

from torch.utils.data import DataLoader
from torchvision import datasets, transforms, models

# carichiamo il dataset e applichiamo le trasformazioni richieste da imagenet
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

val_dataset = datasets.ImageFolder("imagenette2/imagenette2/val", transform=transform)
val_dataloader = DataLoader(val_dataset, batch_size=64, shuffle=False) 

item = next(iter(val_dataloader))

print(item)
print("--------------------------------------------------------------")
input = torch.rand(1,3,256,256)
output = model(input)
print(output)
print(torch.argmax(output, dim=1))
print(output[0][torch.argmax(output)])

"""from torchmetrics.classification import MulticlassAccuracy

num_classes = 1000  # perché il modello è pre-addestrato su ImageNet
accuracy = MulticlassAccuracy(num_classes=num_classes)

with torch.no_grad():
    for inputs, targets in val_dataloader:
        # inputs, targets = inputs.to(device), targets.to(device)
        outputs = model(inputs)
        preds = torch.argmax(outputs, dim=1)
        accuracy.update(preds, targets)

acc = accuracy.compute()
print(f"Accuracy: {acc.item() * 100:.2f}%")"""