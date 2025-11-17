import argparse

def func(val):
    return val.upper()

parser = argparse.ArgumentParser()
parser.add_argument('--string', default='')
args = parser.parse_args()
print(func(args.string))
