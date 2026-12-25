
from .tokens import TokenType


def generate_ast(tokens):

    current = 0

    # Peek
    def peek():
        return tokens[current]

    # Consume Current Token
    def consume_current_token():
        nonlocal current

        current_token = peek()

        if current_token["type"] != TokenType.EOF:
            current += 1

        return current_token

    # Check
    def check(token_type):
        current_token = peek()

        if current_token["type"] == token_type:
            return True
        else:
            return False

    # Consume
    def consume(token_type):
        if check(token_type):
            current_token = consume_current_token()
            return current_token

        else:
            current_token = peek()

            raise SyntaxError(
                f"Syntax Error at line {current_token['line']}, "
                f"column {current_token['column']}: "
                f"Expected {token_type} but found {current_token['type']}."
            )

    # Primary Expression
    def parse_primary():

        ASTObject = {}
        current_token = peek()

        if check(TokenType.INTEGER):
            ASTObject = {
                "type": "IntegerLiteral",
                "value": int(current_token["lexeme"])
            }

            consume_current_token()
            return ASTObject

        if check(TokenType.FLOAT):
            ASTObject = {
                "type": "FloatLiteral",
                "value": float(current_token["lexeme"])
            }

            consume_current_token()
            return ASTObject

        if check(TokenType.BOOLEAN):

            if current_token["lexeme"].lower() == "true":
                ASTObject = {
                    "type": "BooleanLiteral",
                    "value": True
                }

                consume_current_token()
                return ASTObject

            else:
                ASTObject = {
                    "type": "BooleanLiteral",
                    "value": False
                }

                consume_current_token()
                return ASTObject

        if check(TokenType.STRING):
            ASTObject = {
                "type": "StringLiteral",
                "value": current_token["lexeme"][1:-1]
            }

            consume_current_token()
            return ASTObject

        if check(TokenType.IDENTIFIER):
            ASTObject = {
                "type": "Identifier",
                "name": current_token["lexeme"]
            }

            consume_current_token()
            return ASTObject

        if check(TokenType.INPUT):
            ASTObject = {
                "type": "InputExpression"
            }

            consume_current_token()
            return ASTObject

        if check(TokenType.LPAREN):
            consume_current_token()

            ASTObject = parse_expression()

            consume(TokenType.RPAREN)

            return ASTObject

        raise SyntaxError(
            f"Syntax Error at line {current_token['line']}, "
            f"column {current_token['column']}: "
            f"Expected expression but found {current_token['type']}."
        )

    # Unary Expression
    def parse_unary():

        ASTObject = {}

        if check(TokenType.MINUS) or check(TokenType.NOT):

            operator = consume_current_token()

            operand = parse_unary()

            ASTObject = {
                "type": "UnaryExpression",
                "operator": operator["type"],
                "operand": operand
            }

            return ASTObject

        return parse_primary()

    # Multiplicative Expression
    def parse_multiplicative():

        left = parse_unary()

        while (
            check(TokenType.MULTIPLY)
            or check(TokenType.DIVIDE)
            or check(TokenType.MODULUS)
        ):

            operator = consume_current_token()

            right = parse_unary()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Additive Expression
    def parse_additive():

        left = parse_multiplicative()

        while (
            check(TokenType.PLUS)
            or check(TokenType.MINUS)
        ):

            operator = consume_current_token()

            right = parse_multiplicative()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Comparison Expression
    def parse_comparison():

        left = parse_additive()

        while (
            check(TokenType.GREATER_THAN)
            or check(TokenType.LESS_THAN)
            or check(TokenType.GREATER_EQUAL)
            or check(TokenType.LESS_EQUAL)
        ):

            operator = consume_current_token()

            right = parse_additive()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Equality Expression
    def parse_equality():

        left = parse_comparison()

        while (
            check(TokenType.EQUALS)
            or check(TokenType.NOT_EQUALS)
        ):

            operator = consume_current_token()

            right = parse_comparison()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Logical AND
    def parse_logical_and():

        left = parse_equality()

        while check(TokenType.AND):

            operator = consume_current_token()

            right = parse_equality()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Logical OR
    def parse_logical_or():

        left = parse_logical_and()

        while check(TokenType.OR):

            operator = consume_current_token()

            right = parse_logical_and()

            left = {
                "type": "BinaryExpression",
                "operator": operator["type"],
                "left": left,
                "right": right
            }

        return left

    # Expression
    def parse_expression():
        return parse_logical_or()

    # Variable Declaration
    def parse_declaration():

        consume(TokenType.DECLARE)

        Identifier = consume(TokenType.IDENTIFIER)

        consume(TokenType.ASSIGN)

        AST = parse_expression()

        return {
            "type": "VariableDeclaration",
            "identifier": Identifier["lexeme"],
            "value": AST
        }

    # Variable Assignment
    def parse_assignment():

        consume(TokenType.REASSIGN)

        Identifier = consume(TokenType.IDENTIFIER)

        consume(TokenType.TO)

        AST = parse_expression()

        return {
            "type": "AssignmentStatement",
            "identifier": Identifier["lexeme"],
            "value": AST
        }

    # Output Statement
    def parse_output():

        consume(TokenType.OUTPUT)

        AST = parse_expression()

        return {
            "type": "OutputStatement",
            "value": AST
        }

    # If Statement
    def parse_if_statement():

        consume(TokenType.IF)

        expression = parse_expression()

        consume(TokenType.THEN)

        body = parse_block()

        else_if_branches = []

        while check(TokenType.ELSE_IF):

            consume(TokenType.ELSE_IF)

            else_if_expression = parse_expression()

            consume(TokenType.THEN)

            else_if_body = parse_block()

            else_if_branches.append({
                "condition": else_if_expression,
                "body": else_if_body
            })

        else_body = None

        if check(TokenType.ELSE):

            consume(TokenType.ELSE)

            else_body = parse_block()

        consume(TokenType.DONE)

        return {
            "type": "IfStatement",
            "condition": expression,
            "body": body,
            "elseIfBranches": else_if_branches,
            "elseBody": else_body
        }

    # While Statement
    def parse_while_statement():

        consume(TokenType.WHILE)

        condition = parse_expression()

        consume(TokenType.DO)

        body = parse_block()

        consume(TokenType.DONE)

        return {
            "type": "WhileStatement",
            "condition": condition,
            "body": body
        }

    # Statement
    def parse_statement():

        if check(TokenType.DECLARE):
            return parse_declaration()

        if check(TokenType.REASSIGN):
            return parse_assignment()

        if check(TokenType.OUTPUT):
            return parse_output()

        if check(TokenType.IF):
            return parse_if_statement()

        if check(TokenType.WHILE):
            return parse_while_statement()

        current_token = peek()

        raise SyntaxError(
            f"Syntax Error at line {current_token['line']}, "
            f"column {current_token['column']}: "
            f"Expected a statement but found {current_token['type']}."
        )

    # Block
    def parse_block():

        statements = []

        while check(TokenType.NEWLINE):
            consume(TokenType.NEWLINE)

        while (
            not check(TokenType.ELSE_IF)
            and not check(TokenType.ELSE)
            and not check(TokenType.DONE)
            and not check(TokenType.EOF)
        ):

            statement = parse_statement()

            statements.append(statement)

            if (
                check(TokenType.ELSE_IF)
                or check(TokenType.ELSE)
                or check(TokenType.DONE)
                or check(TokenType.EOF)
            ):
                break

            consume(TokenType.NEWLINE)

            while check(TokenType.NEWLINE):
                consume(TokenType.NEWLINE)

        return statements

    # Program
    def parse_program():

        body = parse_block()

        consume(TokenType.EOF)

        return {
            "type": "Program",
            "body": body
        }

    return parse_program()
