import re

def tokenize(code):
    tokens = re.findall(r'"[^"]*"|[A-Za-z_][A-Za-z0-9_]*|\d+|[^\s]', code)

    for token in tokens:
        if token == "spill":
            print(token, "-> OUTPUT_KEYWORD")
        elif token.startswith('"') and token.endswith('"'):
            print(token, "-> TEXT")
        else:
            print(token, "-> UNKNOWN")