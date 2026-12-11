"""
Topic: argparse (Command-Line Arguments)
----------------------------------------
argparse turns a script into a CLI tool:  python train.py data.csv --epochs 20 --verbose
It parses sys.argv, converts types, applies defaults, validates choices and
auto-generates --help.

| Kind        | Example                 | Notes                                |
|-------------|-------------------------|--------------------------------------|
| Positional  | data.csv                | required (unless nargs="?")          |
| Optional    | --epochs 20 / -e 20     | starts with - or --                  |
| type        | type=int / float        | converts the string                  |
| default     | default=10              | used when the argument is missing    |
| choices     | choices=["a", "b"]      | only these values allowed            |
| store_true  | --verbose               | flag: True if present, else False    |

Try:
    python 07_argparse_cli.py
    python 07_argparse_cli.py data.csv --epochs 20 --lr 0.01 --model cnn --verbose
    python 07_argparse_cli.py --help
"""

import argparse


def build_parser():
    parser = argparse.ArgumentParser(
        description="Train a simple model (demo CLI).",
    )

    # 1. Positional argument (nargs="?" makes it optional so the demo runs with no args)
    parser.add_argument("dataset", nargs="?", default="train.csv", help="path to the dataset")

    # 2. Optional arguments with type and default
    parser.add_argument("-e", "--epochs", type=int, default=10, help="number of epochs (default: 10)")
    parser.add_argument("--lr", type=float, default=0.001, help="learning rate")

    # 3. choices
    parser.add_argument("--model", choices=["linear", "cnn", "transformer"], default="linear")

    # 4. Boolean flag
    parser.add_argument("-v", "--verbose", action="store_true", help="print extra details")

    # 5. Multiple values
    parser.add_argument("--layers", type=int, nargs="+", default=[64, 32], help="hidden layer sizes")

    return parser


def main():
    args = build_parser().parse_args()          # reads sys.argv

    print(f"Dataset : {args.dataset}")
    print(f"Model   : {args.model}")
    print(f"Epochs  : {args.epochs} (type {type(args.epochs).__name__})")
    print(f"LR      : {args.lr}")
    print(f"Layers  : {args.layers}")
    if args.verbose:
        print("Verbose : full args ->", vars(args))
    # With no arguments:
    # Dataset : train.csv
    # Model   : linear
    # Epochs  : 10 (type int)
    # LR      : 0.001
    # Layers  : [64, 32]

    # Parsing a custom list (handy for testing without the terminal)
    test = build_parser().parse_args(["data.csv", "--epochs", "5", "--model", "cnn", "-v"])
    print("\nTest parse:", test.dataset, test.epochs, test.model, test.verbose)
    # Test parse: data.csv 5 cnn True

    # Invalid input -> argparse prints an error and exits with code 2, e.g.
    # --epochs abc       -> error: argument -e/--epochs: invalid int value: 'abc'
    # --model rnn        -> error: argument --model: invalid choice: 'rnn'


if __name__ == "__main__":
    main()
