import argparse
import sys
from pathlib import Path

from compiler.normalizer import normalize_source
from compiler.lexer import tokenize, LexerError
from compiler.parser import Parser, ParserError
from compiler.semantic import SemanticAnalyzer, SemanticError
from runtime.interpreter import RBInterpreter, RBRuntimeError

RB_VERSION = "0.1.0"


def load_program(filename):
    path = Path(filename)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    if path.suffix.lower() != ".rbl":
        raise ValueError("RB programs must use the .rbl extension.")

    source = path.read_text(encoding="utf-8-sig")
    normalized = normalize_source(source)
    tokens = tokenize(normalized)

    program = Parser(tokens).parse()
    SemanticAnalyzer().analyze(program)

    return program, tokens


def run_file(filename):
    program, _ = load_program(filename)

    print("\nRB PROGRAM OUTPUT")
    print("=" * 45)

    RBInterpreter().run(program)

    print("=" * 45)
    print("RB program executed successfully!")


def check_file(filename):
    load_program(filename)

    print("\nRB CHECK")
    print("=" * 45)
    print("No errors found!")
    print("RB program is valid.")
    print("=" * 45)


def show_tokens(filename):
    _, tokens = load_program(filename)

    print("\nRB LEXER OUTPUT")
    print("=" * 55)

    for token in tokens:
        print(token)

    print("=" * 55)
    print(f"Total tokens: {len(tokens) - 1}")


def main():
    cli = argparse.ArgumentParser(
        prog="rb",
        description="RB Language - Rule Breaker Language"
    )

    cli.add_argument(
        "--version",
        action="version",
        version=f"RB Language {RB_VERSION}"
    )

    commands = cli.add_subparsers(
        dest="command",
        required=True
    )

    run_command = commands.add_parser(
        "run",
        help="Run an RB program"
    )
    run_command.add_argument("file")

    check_command = commands.add_parser(
        "check",
        help="Check an RB program"
    )
    check_command.add_argument("file")

    tokens_command = commands.add_parser(
        "tokens",
        help="Display program tokens"
    )
    tokens_command.add_argument("file")

    # Allow the packaged run.exe to accept:
    # run hello.rbl
    if (
        Path(sys.argv[0]).stem.lower() == "run"
        and len(sys.argv) > 1
        and sys.argv[1] not in {
            "run", "check", "tokens",
            "--help", "--version"
        }
    ):
        sys.argv.insert(1, "run")

    args = cli.parse_args()

    try:
        if args.command == "run":
            run_file(args.file)

        elif args.command == "check":
            check_file(args.file)

        elif args.command == "tokens":
            show_tokens(args.file)

    except (
        OSError,
        ValueError,
        LexerError,
        ParserError,
        SemanticError,
        RBRuntimeError,
        EOFError,
    ) as error:
        print(f"RB Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

