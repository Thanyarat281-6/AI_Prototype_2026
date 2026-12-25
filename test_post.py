import requests
import json

url = 'http://localhost:5001/request_POST'
myobj = {
            'name':'Thanyarat',
            'age' : 21
        }
        
x = requests.post(url, data = json.dumps(myobj))
output = json.loads(x.text)
print(output['y'])
