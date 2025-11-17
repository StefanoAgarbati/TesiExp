class Evaluator:

    def __init__(self, model, dataloader):
        self.metrics = []
        self.model = model
        self.dataloader = dataloader
    
    def add_metric(self, a_metric):
        self.metrics.append(a_metric)
    
    
    def run(self):
        dataloader = self.get_dataloader()
        for x, y in dataloader.get_iterator():
            y_pred = self.model.predict(x)
            for metric in self.get_metrics():
                metric.update(y_pred=y_pred, y_target=y)
        evaluation_result = self.get_evaluation_result(self.get_metrics())
        return evaluation_result
    
    def get_evaluation_result(self, metrics):
        evaluation_result = []
        for metric in metrics:
            result = metric.compute()
            evaluation_result.append(result)
        return evaluation_result

    def get_dataloader(self):
        return self.dataloader
    
    def get_model(self):
        return self.model
    
    def get_metrics(self):
        return self.metrics