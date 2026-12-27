import re
import sys
from dataclasses import dataclass


KEYWORDS = {
    "keep", "change", "take", "show",
    "if", "otherwise", "repeat", "while",
    "from", "to", "at", "stop", "skip",
    "define", "give", "with", "end",
    "true", "false", "and", "or", "not"
}


@dataclass
class Token:
    type: str
    value: str
    line: int
    column: int

    def __str__(self):
        return (
            f"{self.type:<12} "
            f"{self.value!r:<18} "
            f"Line {self.line}, Column {self.column}"
        )


TOKEN_PATTERN = re.compile(
    r"""
    (?P<NUMBER>\d+\.\d+|\d+)
    |(?P<STRING>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')
    |(?P<IDENTIFIER>[A-Za-z_][A-Za-z0-9_]*)
    |(?P<OPERATOR>==|!=|>=|<=|[+\-*/%=<>])
    |(?P<PUNCTUATION>[()\[\],])
    |(?P<COMMENT>\#[^\n]*)
    |(?P<SPACE>[ \t]+)
    |(?P<NEWLINE>\n)
    |(?P<MISMATCH>.)
    """,
    re.VERBOSE
)


class LexerError(Exception):
    pass


def tokenize(source):
    tokens = []

    line = 1
    column = 1

    for match in TOKEN_PATTERN.finditer(source):

        kind = match.lastgroup
        value = match.group()

        if kind == "SPACE" or kind == "COMMENT":
            column += len(value)
            continue

        if kind == "NEWLINE":
            tokens.append(Token("NEWLINE", "\\n", line, column))
            line += 1
            column = 1
            continue

        if kind == "MISMATCH":
            raise LexerError(
                f"Unexpected character {value!r} "
                f"at line {line}, column {column}"
            )

        if kind == "IDENTIFIER":
            if value.lower() in KEYWORDS:
                kind = "KEYWORD"

        tokens.append(Token(kind, value, line, column))

        column += len(value)

    tokens.append(Token("EOF", "", line, column))

    return tokens


def main():

    if len(sys.argv) < 2:
        print("Usage: python -m compiler.lexer <file.rbl>")
        return

    filename = sys.argv[1]

    try:
        with open(filename, "r", encoding="utf-8-sig") as file:
            source = file.read()

        tokens = tokenize(source)

        print("\nRB LEXER OUTPUT")
        print("=" * 55)

        for token in tokens:
            print(token)

        print("=" * 55)
        print(f"Total tokens: {len(tokens) - 1}")
        print("Lexical analysis completed successfully.")

    except (OSError, LexerError) as error:
        print(f"Lexer Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()


