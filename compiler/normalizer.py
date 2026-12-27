
import re


KEYWORDS = {
    "keep", "change", "take", "show",
    "if", "otherwise", "repeat", "while",
    "from", "to", "stop", "skip",
    "define", "give", "end"
}

OPERATORS = re.compile(
    r"\s*(==|!=|>=|<=|[=<>+*/%])\s*"
)

KEYWORD_PATTERN = re.compile(
    r"\b(" + "|".join(sorted(KEYWORDS, key=len, reverse=True))
    + r"|true|false)\b",
    re.IGNORECASE
)


def normalize_line(line):
    """Normalize one RB instruction."""

    # Remove leading and trailing whitespace
    line = line.strip()

    if not line:
        return ""

    # Remove an optional trailing semicolon
    if line.endswith(";"):
        line = line[:-1].rstrip()

    # Preserve strings while normalizing code outside them
    parts = re.split(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')', line)

    for i in range(len(parts)):
        # Quoted strings must remain unchanged
        if i % 2 == 1:
            continue

        part = parts[i]

        # Normalize operators
        part = OPERATORS.sub(
            lambda match: f" {match.group(1)} ",
            part
        )

        # Normalize keyword capitalization
        part = KEYWORD_PATTERN.sub(
            lambda match: match.group(0).lower(),
            part
        )

        # Remove unnecessary whitespace
        part = re.sub(r"[ \t]+", " ", part)

        parts[i] = part.strip()

    return "".join(parts).strip()


def normalize_source(source):
    """Normalize an entire RB program."""

    lines = source.splitlines()

    result = []
    block_stack = []

    for original_line in lines:

        line = normalize_line(original_line)

        if not line:
            if result and result[-1] != "":
                result.append("")
            continue

        # Dedent block-ending instructions
        if line == "end" and block_stack:
            block_stack.pop()

        # Otherwise belongs at the same indentation
        # level as its corresponding if
        indent_level = len(block_stack)

        if line == "otherwise":
            indent_level = max(0, indent_level - 1)

        formatted = "    " * indent_level + line
        result.append(formatted)

        # Recognize block-opening instructions
        first_word = line.split(maxsplit=1)[0]

        if first_word in {"if", "repeat", "define"}:
            block_stack.append(first_word)

    # Remove unnecessary blank lines at the end
    while result and result[-1] == "":
        result.pop()

    return "\n".join(result)


if __name__ == "__main__":

    sample = """
KEEP a=10
keep b   =20
if a>=b
show a
otherwise
show b
end
"""

    print("Original RB Program:")
    print(sample)

    print("\nNormalized RB Program:")
    print(normalize_source(sample))
