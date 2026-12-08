import time
import argparse

def parse_input():
    parser = argparse.ArgumentParser()
    
    parser.add_argument(
        '--round',
        type=int, 
        required=True,
        help='number of rounds for the programto run'
    )
    
    args = parser.parse_args()
    return args

if name == "main" :
    input_v = parse_input()
    
    for i in range(input_v.round):
        time.sleep(1)
        print(f'xxx{i}xxx')
