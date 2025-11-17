from torchvision.models import MobileNet_V3_Large_Weights

class PyTorchModelWeightsFactory:

    @staticmethod
    def create_weights(type):
        match type:
            case "MobileNetV3_Large_Imagenet_V2":
                return MobileNet_V3_Large_Weights.DEFAULT
            case "No_Weights":
                return None