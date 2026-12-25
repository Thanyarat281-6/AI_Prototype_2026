import requests
import json
import time
import argparse

def parse_input():
    parser = argparse.ArgumentParser()
    
    parser.add_argument(
        '--address', 
        required=True,
        help='number of rounds for the programto run'
    )
    
    args = parser.parse_args()
    return args

if __name__ == "__main__" :
    input_v = parse_input()

    myobj = {
        'name':'Thanyarat',
        'program':'sids'

        }
    x = requests.post(url, data=json.dumps(myobj))
    output = json.leads(x.text)
    print(output['y'])
