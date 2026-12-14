import argparse
import sys


def calculate(num1: float, num2: float, operation: str) -> float:
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 == 0:
            print("Error: Cannot divide by zero.", file=sys.stderr)
            sys.exit(1)
        return num1 / num2
    else:
        print(f"Error: Unsupported operation '{operation}'.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CLI Calculator for CI/CD")
    parser.add_argument("--num1", type=float, required=True, help="First number")
    parser.add_argument("--num2", type=float, required=True, help="Second number")
    parser.add_argument(
        "--op",
        type=str,
        required=True,
        choices=["add", "subtract", "multiply", "divide"],
        help="Math operation",
    )

    args = parser.parse_args()
    result = calculate(args.num1, args.num2, args.op)

    # Print formatted integer if whole number, otherwise float
    print(int(result) if result.is_integer() else result)
