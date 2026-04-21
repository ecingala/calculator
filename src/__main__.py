import argparse
import sys
from src.calculator import add, subtract, multiply, divide

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def main():
    parser = argparse.ArgumentParser(description="Command-line calculator")
    parser.add_argument("operation", choices=OPERATIONS, help="Operation to perform")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("b", type=float, help="Second number")
    args = parser.parse_args()

    try:
        result = OPERATIONS[args.operation](args.a, args.b)
        print(result)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
