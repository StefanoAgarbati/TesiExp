from data.Dataloader import Dataloader
from torchvision import datasets
from torch.utils.data import DataLoader
from data.PyTorchTransform import PyTorchTransforms

class PyTorchDataloader(Dataloader):
    def __init__(self, dataset_name, path, batch_size, shuffle):
        super().__init__(dataset_name, path, batch_size, shuffle)
        self.dataloader = self.init_dataloader()

    def get_iterator(self):
        return iter(self.dataloader)

    def init_dataloader(self):
        print("PytorchDataloader-init_dataloader-path ", self.path)
        transforms = PyTorchTransforms.get_transforms_for_dataset(self.dataset_name)
        dataset = datasets.ImageFolder(self. path, transform=transforms)
        dataloader = DataLoader(dataset, batch_size=self.batch_size, shuffle=self.shuffle)
        return dataloader

    
    
