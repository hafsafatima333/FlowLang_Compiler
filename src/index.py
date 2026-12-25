
from .lexer import generate_tokens
from .parser import generate_ast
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

    # Generate Tokens
    print("\n========== TOKENS ==========")
    pprint(tokens, indent=4, sort_dicts=False)

    # Generate Abstract Syntax Tree
    try:
        ast = generate_ast(tokens)

        print("\n========== ABSTRACT SYNTAX TREE ==========")
        pprint(ast, indent=4, sort_dicts=False)

    except SyntaxError as error:
        print(f"\nSyntax Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
