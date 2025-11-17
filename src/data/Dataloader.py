from abc import ABC, abstractmethod


class Dataloader(ABC):

    def __init__(self, dataset_name, path, batch_size, shuffle):
        super().__init__()
        self.dataset_name = dataset_name
        self.path = path
        self.batch_size = batch_size
        self.shuffle = shuffle
            
    @abstractmethod
    def get_iterator(self):
        pass

    def get_name(self):
        return self.dataset_name