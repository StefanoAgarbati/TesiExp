import json

f = open("results.json")
data = json.load(f)
f.close()
data['results'].append({"model": "mobilenet"})
f = open("results.json", "w", encoding="utf-8")
json.dump(data, f, indent=4)
print(data)