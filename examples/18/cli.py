import argparse
import sys

print("sys.argv:", sys.argv)
parser = argparse.ArgumentParser(description="Make a prompt.")
parser.add_argument("topic")
parser.add_argument("--words", type=int, default=50)
args = parser.parse_args()
print(f"Explain {args.topic} in {args.words} words.")
