class TokenType:
    DECLARE = "DECLARE"
    ASSIGN = "ASSIGN"
    REASSIGN = "REASSIGN"

    PLUS = "PLUS"
    MINUS = "MINUS"
    MULTIPLY = "MULTIPLY"
    DIVIDE = "DIVIDE"
    MODULUS = "MODULUS"

    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"
    GREATER_EQUAL = "GREATER_EQUAL"
    LESS_EQUAL = "LESS_EQUAL"

    AND = "AND"
    OR = "OR"
    NOT = "NOT"

    INPUT = "INPUT"
    OUTPUT = "OUPUT"

    IF = "IF"
    ELSE_IF = "ELSE_IF"
    ELSE = "ELSE"
    THEN = "THEN"
    DONE = "DONE"

    WHILE = "WHILE"
    DO = "DO"

    IDENTIFIER = "IDENTIFIER"
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"

    INTEGER = "INTEGER"
    FLOAT = "FLOAT"
    STRING = "STRING"
    BOOLEAN = "BOOLEAN"

    NEWLINE = "NEWLINE"
    EOF = "EOF"


KEYWORDS = {
    "yo": TokenType.DECLARE,
    "be": TokenType.ASSIGN,
    "make": TokenType.REASSIGN,
    "plus": TokenType.PLUS,
    "minus": TokenType.MINUS,
    "times": TokenType.MULTIPLY,
    "over": TokenType.DIVIDE,
    "rem": TokenType.MODULUS,
    "above": TokenType.GREATER_THAN,
    "below": TokenType.LESS_THAN,
    "equals": TokenType.EQUALS,
    "not_equals": TokenType.NOT_EQUALS,
    "at_least": TokenType.GREATER_EQUAL,
    "at_most": TokenType.LESS_EQUAL,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT,
    "ask": TokenType.INPUT,
    "disp": TokenType.OUTPUT,
    "say": TokenType.OUTPUT,
    "check": TokenType.IF,
    "orcheck": TokenType.ELSE_IF,
    "otherwise": TokenType.ELSE,
    "then": TokenType.THEN,
    "done": TokenType.DONE,
    "keep": TokenType.WHILE,
    "do": TokenType.DO,
    "true": TokenType.BOOLEAN,
    "false": TokenType.BOOLEAN,
}
