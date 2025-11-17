from services.ResultsService import ResultsService
import json

class ResultsServiceJson(ResultsService):

    def __init__(self):
        super().__init__()
        self.pathname = "results.json"
    
    def add_result(self, model_name, metric_result):
        f = open(self.pathname, 'r')
        data = json.load(f)
        f.close()
        if len(data['results']) == 0:
            self.add_item(data, model_name, metric_result)
        else:
            exists = False
            for item in data['results']:
                if item['model'] == model_name:
                    item[metric_result.get_metric_name()] = metric_result.get_metric_result()
                    exists = True
            if not exists:
               self.add_item(data, model_name, metric_result)
        f = open(self.pathname, "w", encoding="utf-8")
        json.dump(data, f, indent=4)
        f.close()
    
    def add_item(self, data, model_name, metric_result):
         data['results'].append({"model": model_name, metric_result.get_metric_name() : metric_result.get_metric_result()})
            
    
