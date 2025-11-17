from data.PyTorchDataloader import PyTorchDataloader


class DataloaderFactory:

    @staticmethod
    def create_dataloader(type, dataset_name, path, batch_size, shuffle):
        if type == 'pytorch':
            return PyTorchDataloader(dataset_name, path, batch_size, shuffle)
        if type == 'tensorflow':
            return None
        return None
    

"""def test():
    dataloader = DataloaderFactory.create_dataloader('pytorch', 'imagenet1k', 'imagenetval', 32, False)
    print(dataloader)

test()"""