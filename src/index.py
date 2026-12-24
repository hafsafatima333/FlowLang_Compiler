
from .lexer import generate_tokens
from pprint import pprint


def main():
    with open("examples/program.flow", "r") as file:
        source_code = file.read()

    result = generate_tokens(source_code)

    tokens = result["tokens"]
    errors = result["errors"]

    # Check if lexical errors exist
    if errors:

        for error in errors:
            print(
                f"Lexical Error at line {error['line']}, "
                f"column {error['column']}: "
                f"{error['message']} '{error['lexeme']}'"
            )

        print(f"Compilation failed: {len(errors)} lexical error(s).")

        raise SystemExit(1)

    else:
        pprint(tokens, indent=4, sort_dicts=False)


if __name__ == "__main__":
    main()
