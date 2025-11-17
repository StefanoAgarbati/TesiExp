from torchvision import transforms

class PyTorchTransforms:

    @staticmethod
    def get_transforms_for_dataset(dataset_name):
        match dataset_name:
            case DatasetName.Imagenet1K:
                return PyTorchTransforms.get_Imagenet1k_transforms()
        return None
    
    @staticmethod
    def get_Imagenet1k_transforms():
        transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])])
        return transform

class DatasetName:
    Imagenet1K = 'imagenet1k'
