from .tokens import KEYWORDS, TokenType
import re



integer_pattern = r"[0-9]+"
float_pattern = r"[0-9]+\.[0-9]+"
identifier_pattern = r"[a-zA-Z_][a-zA-Z0-9_]*"
string_pattern = r'"[^"\r\n]*"'


def generate_tokens(source_code):
    tokens = []
    current_lexeme = ""
    inside_string = False

    for char in source_code:

        if char == '"':
            current_lexeme += char 

            if inside_string == False:
                inside_string = True
            else :
                inside_string = False

                token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme)}
                tokens.append(token)
                current_lexeme = ""


#handling newline and carriage return example --> "Hello\r\nWorld"
        elif inside_string ==True and char in "\r\n":
            token = {"lexeme": current_lexeme ,"type": TokenType.UNCLASSIFIED}
            tokens.append(token)
            current_lexeme =""
            inside_string = False



        elif inside_string == True:
            current_lexeme += char


        elif char.isspace():
            if current_lexeme:
                  #2nd keyword "x" doesnt exist in KEYWORDS
                # if current_lexeme in KEYWORDS:
                #     # KEYWORDS[here insert the values like here its value is (DECLARE)]
                #     token_type = KEYWORDS[current_lexeme]
                # else:
                #     token_type = TokenType.IDENTIFIER

                token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme)}

                tokens.append(token)
                current_lexeme = ""



        else:
            current_lexeme += char

    #if the string doesnt contain closing (") it'll mark as UNCLASSIFIED 
    if current_lexeme:
        if inside_string == True:
            token_type = TokenType.UNCLASSIFIED

        else : 
            token_type= classify_lexeme_type(current_lexeme)


        token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme)}

        tokens.append(token)

    return tokens




def classify_lexeme_type(lexeme):
    lower_case_lexeme = lexeme.lower()

    if lower_case_lexeme in KEYWORDS:
        return KEYWORDS[lower_case_lexeme]

    elif re.fullmatch(integer_pattern, lexeme):
        return TokenType.INTEGER

    elif re.fullmatch(float_pattern,lexeme):
        return TokenType.FLOAT

    elif re.fullmatch(identifier_pattern, lexeme):
        return TokenType.IDENTIFIER
    
    elif re.fullmatch(string_pattern, lexeme):
        return TokenType.STRING

    else:
        return TokenType.UNCLASSIFIED