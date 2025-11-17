class SaveModelUseCase:

    def __init__(self, model, pathname, model_service):
        self.model = model
        self.pathname = pathname
        self.model_service = model_service

    def execute(self):
        return self.model_service.save_model(self.model, self.pathname)