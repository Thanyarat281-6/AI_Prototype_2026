import requests
import json
import argparse

def parse_input():
    parser = argparse.ArgumentParser()
    parser.add_argument('--address', required=True, help='API URL')
    return parser.parse_args()

url = parse_input().address
myobj = {
    'name': 'Thanyarat',
    'age': 21
}

x = requests.post(url, data=json.dumps(myobj))
output = json.loads(x.text)
print(output['y'])