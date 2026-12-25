from .tokens import KEYWORDS, TokenType
import re
from difflib import get_close_matches


integer_pattern = r"[0-9]+"
float_pattern = r"[0-9]+\.[0-9]+"
identifier_pattern = r"[a-zA-Z_][a-zA-Z0-9_]*"
string_pattern = r'"[^"\r\n]*"'


def generate_tokens(source_code):
    tokens = []
    errors = []
    current_lexeme = ""
    inside_string = False
    inside_comment = False; 
    line = 1
    column = 1
    column_start = column 


    for char in source_code:

#handling comments
        if inside_comment == True:
            # if char in "\r\n":
            #     inside_comment = False
            if char == "\n":
                inside_comment = False
                token = {"lexeme": char , "type": TokenType.NEWLINE , "line": line,"column": column}
                tokens.append(token)
                line += 1
                column = 1
                column_start = column 

            elif char == "\r":
                inside_comment = False
                column += 1

            else : 
                column += 1


# STRING STARTING LOGIC
#when the char is '"' and we didn't enter in the string 
        elif char == '"' and inside_string == False:
            if current_lexeme :
                token = {
            "lexeme": current_lexeme,
            "type": classify_lexeme_type(current_lexeme),
            "line": line,
            "column": column_start
        }
                tokens.append(token)
                current_lexeme = ""

            column_start = column 
            current_lexeme += char
            inside_string = True
            column += 1 

# STRING CLOSING LOGIC
#when the char is '"' and we already inside the string 
        elif char == '"' and inside_string == True:
            current_lexeme += char 
            inside_string = False
            token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme)
                     , "line": line , "column": column_start}
            tokens.append(token)
            current_lexeme = "" #now empty the string 
            column += 1


#  NEWLINE INSIDE STRING
#If there is a new line or line break before the closing quote,
#If a string starts, hits a new line, and isn't closed yet,
        elif inside_string == True and char in  "\r\n":
             # Incomplete string  UNCLASSIFIED token generate.
                token = {"lexeme": current_lexeme,"type": TokenType.UNCLASSIFIED,
                         "line": line,"column": column_start}
                tokens.append(token)
                current_lexeme = ""
                inside_string = False 

                if char == "\n":
                    token = {"lexeme": char, "type": TokenType.NEWLINE, "line": line , "column": column }
                    tokens.append(token)
                    line += 1
                    column = 1
                    column_start = column 

# STRING CHARACTERS HANDLING
        elif inside_string == True :
            current_lexeme += char 
            column += 1




 #comments handling 
        elif char == "-":
            if current_lexeme :
                token = {"lexeme": current_lexeme , "type": classify_lexeme_type(current_lexeme), "line": line , "column": column_start}
                tokens.append(token)
                current_lexeme = ""

           
            inside_comment = True
            column += 1



 #parenthesis handling 
         #10(5)
        elif char == "(" or char == ")":  #(   , )
            if current_lexeme: #10 , 5 
                token = {"lexeme": current_lexeme , "type": classify_lexeme_type(current_lexeme),  "line": line, "column": column_start}
                tokens.append(token)
                current_lexeme =""  # 10 becomes empty then 5 becomes empty 
               #lexeme = ( , type = Lparen on below line  ||==> lexeme: ) , type : Rparen
            token = {"lexeme": char , "type": classify_lexeme_type(char),  "line": line, "column": column}
            tokens.append(token)
            column += 1




#\n logic
        elif char == "\n":
            if current_lexeme :
                token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme),  "line": line,"column": column_start}
                tokens.append(token)
                current_lexeme =""

            token = { "lexeme" : char ,"type":  TokenType.NEWLINE,  "line": line,"column": column}
            tokens.append(token)
            line += 1
            column = 1
            column_start = column 



        elif char == "\r":
            if current_lexeme:
                 token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme), "line": line,"column": column_start}
                 tokens.append(token)
                 current_lexeme =""

            column += 1


        elif char.isspace():
            if current_lexeme:
                  #2nd keyword "x" doesnt exist in KEYWORDS
                # if current_lexeme in KEYWORDS:
                #     # KEYWORDS[here insert the values like here its value is (DECLARE)]
                #     token_type = KEYWORDS[current_lexeme]
                # else:
                #     token_type = TokenType.IDENTIFIER

                token = {"lexeme": current_lexeme, "type": classify_lexeme_type(current_lexeme), "line":line, "column": column_start}

                tokens.append(token)
                current_lexeme = ""

            column += 1



#yo age as 20;
#y column =1 , startcol => 1
# o column =2 , startcol => 1
# " " 
        else:
            if current_lexeme == "":
                column_start = column

            current_lexeme += char
            column += 1

    #if the string doesnt contain closing (") it'll mark as UNCLASSIFIED 
    if current_lexeme:
        if inside_string == True:
            token_type = TokenType.UNCLASSIFIED


    # Final lexeme handling:
    # After the loop ends, check if any lexeme is left in current_lexeme.
    # Classify it and append its token to the tokens list.
        else : 
            token_type= classify_lexeme_type(current_lexeme)


        token = {"lexeme": current_lexeme, "type":  token_type,  "line": line,
            "column": column_start}

        tokens.append(token)

#EOF 
       
    token = {
        "lexeme": "",
        "type": TokenType.EOF,
        "line": line,
        "column": column
    }
    tokens.append(token)

    # Error Handling
    for token in tokens:
        if token["type"] == TokenType.UNCLASSIFIED:

            error = {
                "lexeme": token["lexeme"],
                "message": classify_lexeme_error(token["lexeme"]),
                "line": token["line"],
                "column": token["column"]
            }

            errors.append(error)

    # Return tokens and errors
    return {
        "tokens": tokens,
        "errors": errors
    }



def is_misspelled_keyword(lexeme):
      matches = get_close_matches(
        lexeme.lower(),
        KEYWORDS.keys(),
        n=1,
        cutoff=0.85
      )

      return len(matches) > 0




def classify_lexeme_type(lexeme):

    lower_case_lexeme = lexeme.lower()

    if lower_case_lexeme in KEYWORDS:
        return KEYWORDS[lower_case_lexeme]

    elif re.fullmatch(integer_pattern, lexeme):
        return TokenType.INTEGER

    elif re.fullmatch(float_pattern, lexeme):
        return TokenType.FLOAT

    elif re.fullmatch(identifier_pattern, lexeme):
        if is_misspelled_keyword(lexeme):
            return TokenType.UNCLASSIFIED

        return TokenType.IDENTIFIER

    elif re.fullmatch(string_pattern, lexeme):
        return TokenType.STRING

    elif lexeme == "(":
        return TokenType.LPAREN

    elif lexeme == ")":
        return TokenType.RPAREN

    else:
        return TokenType.UNCLASSIFIED




def classify_lexeme_error(lexeme):

    if lexeme.startswith('"'):
        return "Unterminated string literal"

    elif re.fullmatch(r"[0-9.]+", lexeme) and re.search(r"[0-9]", lexeme):
        return "Invalid numeric literal"

    elif re.fullmatch(r"[0-9]+[a-zA-Z_][a-zA-Z0-9_]*", lexeme):
        return "Invalid identifier"


    elif re.fullmatch(identifier_pattern, lexeme) and is_misspelled_keyword(lexeme):
      return "Unknown or misspelled keyword"

    else:
        return "Invalid lexeme"