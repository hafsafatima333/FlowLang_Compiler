from .tokens import KEYWORDS, TokenType
import re



integer_pattern = r"[0-9]+"
float_pattern = r"[0-9]+\.[0-9]+"
identifier_pattern = r"[a-zA-Z_][a-zA-Z0-9_]*"
string_pattern = r'"[^"\r\n]*"'


def generate_tokens(source_code):
    tokens = []
    current_lexeme = ""

    for char in source_code:
        if char.isspace():
            if current_lexeme:
                  #2nd keyword "x" doesnt exist in KEYWORDS
                if current_lexeme in KEYWORDS:
                    # KEYWORDS[here insert the values like here its value is (DECLARE)]
                    token_type = KEYWORDS[current_lexeme]
                else:
                    token_type = TokenType.IDENTIFIER

                token = {"lexeme": current_lexeme, "type": token_type}

                tokens.append(token)
                current_lexeme = ""

        else:
            current_lexeme += char

    if current_lexeme:
        if current_lexeme in KEYWORDS:
            token_type = KEYWORDS[current_lexeme]
        else:
            token_type = TokenType.IDENTIFIER

        token = {"lexeme": current_lexeme, "type": token_type}

        tokens.append(token)

    return tokens
