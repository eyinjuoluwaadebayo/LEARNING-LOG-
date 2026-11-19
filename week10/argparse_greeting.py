import argparse


parser = argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("--shout", action="store_true")

args = parser.parse_args()

message = f"Hello {args.name}"

if args.shout:
    print(message.upper())
else:
    print(message)
