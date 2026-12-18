
class TokenType:

    # Variable operations
    DECLARE = "DECLARE"
    ASSIGN = "ASSIGN"
    REASSIGN = "REASSIGN"

    # Arithmetic operators
    PLUS = "PLUS"
    MINUS = "MINUS"
    MULTIPLY = "MULTIPLY"
    DIVIDE = "DIVIDE"

    # Relational operators
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"

    # Input / Output
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"

    # Conditional statements
    IF = "IF"
    ELSE = "ELSE"
    START = "START"
    DONE = "DONE"

    # Looping
    LOOP = "LOOP"
    WHILE = "WHILE"
    BOOST = "BOOST"
    DROP = "DROP"
    BY = "BY"

    # Additional keyword
    TO = "TO"

    # Data types
    INTEGER = "INTEGER"
    FLOAT = "FLOAT"
    STRING = "STRING"
    BOOLEAN = "BOOLEAN"

    # Other tokens
    IDENTIFIER = "IDENTIFIER"
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    NEWLINE = "NEWLINE"
    EOF = "EOF"
    UNCLASSIFIED = "UNCLASSIFIED"


KEYWORDS = {

    # Variable operations
    "yo": TokenType.DECLARE,
    "as": TokenType.ASSIGN,
    "set": TokenType.REASSIGN,
    "to": TokenType.TO,

    # Arithmetic
    "plus": TokenType.PLUS,
    "minus": TokenType.MINUS,
    "times": TokenType.MULTIPLY,
    "divide": TokenType.DIVIDE,

    # Relational
    "bet": TokenType.GREATER_THAN,
    "lowkey": TokenType.LESS_THAN,
    "equals": TokenType.EQUALS,
    "different": TokenType.NOT_EQUALS,

    # Input / Output
    "gimme": TokenType.INPUT,
    "spill": TokenType.OUTPUT,

    # Conditional
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "start": TokenType.START,
    "done": TokenType.DONE,

    # Looping
    "loop": TokenType.LOOP,
    "while": TokenType.WHILE,
    "boost": TokenType.BOOST,
    "drop": TokenType.DROP,
    "by": TokenType.BY,

    # Boolean
    "true": TokenType.BOOLEAN,
    "false": TokenType.BOOLEAN
}
