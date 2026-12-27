from compiler.lexer import tokenize
from compiler.ast import (
    Program,
    VariableDeclaration,
    ChangeStatement,
    TakeStatement,
    ShowStatement,
    IfStatement,
    RepeatStatement,
    WhileStatement,
    StopStatement,
    SkipStatement,
    FunctionDefinition,
    ReturnStatement,
    FunctionCall,
    ArrayLiteral,
    ArrayAccess,
    ArrayChangeStatement,
    Literal,
    Variable,
    BinaryExpression,
    UnaryExpression
)


class ParserError(Exception):
    pass


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        return self.tokens[self.position]

    def advance(self):
        token = self.current()
        if token.type != "EOF":
            self.position += 1
        return token

    def skip_newlines(self):
        while self.current().type == "NEWLINE":
            self.advance()

    def expect(self, value):
        token = self.current()

        if token.value.lower() != value:
            raise ParserError(
                f"Expected '{value}' at line {token.line}"
            )

        return self.advance()

    def expect_identifier(self, message):
        token = self.advance()

        if token.type != "IDENTIFIER":
            raise ParserError(
                f"{message} at line {token.line}"
            )

        return token

    def parse(self):
        statements = []
        self.skip_newlines()

        while self.current().type != "EOF":
            statements.append(self.parse_statement())
            self.skip_newlines()

        return Program(statements)

    def parse_statement(self):

        token = self.current()
        keyword = token.value.lower()

        if keyword == "keep":
            return self.parse_variable()

        if keyword == "change":
            return self.parse_change()

        if keyword == "take":
            return self.parse_take()

        if keyword == "show":
            return self.parse_show()

        if keyword == "if":
            return self.parse_if()

        if keyword == "repeat":
            return self.parse_repeat()

        if keyword == "stop":
            self.advance()
            return StopStatement()

        if keyword == "skip":
            self.advance()
            return SkipStatement()

        if keyword == "define":
            return self.parse_function()

        if keyword == "give":
            return self.parse_return()

        raise ParserError(
            f"Unknown instruction '{token.value}' "
            f"at line {token.line}"
        )

    def parse_variable(self):

        self.expect("keep")
        name = self.expect_identifier("Expected variable name")
        self.expect("=")

        value = self.parse_expression()

        return VariableDeclaration(name.value, value)

    def parse_change(self):

        self.expect("change")

        name = self.expect_identifier(
            "Expected variable name after 'change'"
        )

        if self.current().value.lower() == "at":

            self.advance()
            index = self.parse_expression()

            self.expect("to")
            value = self.parse_expression()

            return ArrayChangeStatement(
                name.value, index, value
            )

        self.expect("=")
        value = self.parse_expression()

        return ChangeStatement(name.value, value)

    def parse_take(self):

        self.expect("take")
        name = self.expect_identifier(
            "Expected variable name after 'take'"
        )

        return TakeStatement(name.value)

    def parse_show(self):

        self.expect("show")
        return ShowStatement(self.parse_expression())

    def parse_if(self):

        self.expect("if")
        condition = self.parse_expression()
        self.skip_newlines()

        body = []

        while (
            self.current().type != "EOF"
            and self.current().value.lower()
            not in {"otherwise", "end"}
        ):
            body.append(self.parse_statement())
            self.skip_newlines()

        otherwise_body = []

        if self.current().value.lower() == "otherwise":

            self.advance()
            self.skip_newlines()

            while (
                self.current().type != "EOF"
                and self.current().value.lower() != "end"
            ):
                otherwise_body.append(
                    self.parse_statement()
                )
                self.skip_newlines()

        self.expect("end")

        return IfStatement(
            condition, body, otherwise_body
        )

    def parse_repeat(self):

        self.expect("repeat")

        if self.current().value.lower() == "while":

            self.advance()
            condition = self.parse_expression()
            self.skip_newlines()

            body = []

            while (
                self.current().type != "EOF"
                and self.current().value.lower() != "end"
            ):
                body.append(self.parse_statement())
                self.skip_newlines()

            self.expect("end")

            return WhileStatement(condition, body)

        name = self.expect_identifier(
            "Expected loop variable after 'repeat'"
        )

        self.expect("from")
        start = self.parse_expression()

        self.expect("to")
        end = self.parse_expression()

        self.skip_newlines()
        body = []

        while (
            self.current().type != "EOF"
            and self.current().value.lower() != "end"
        ):
            body.append(self.parse_statement())
            self.skip_newlines()

        self.expect("end")

        return RepeatStatement(
            name.value, start, end, body
        )

    def parse_function(self):

        self.expect("define")

        name = self.expect_identifier(
            "Expected function name"
        )

        self.expect("with")
        parameters = []

        parameter = self.expect_identifier(
            "Expected function parameter"
        )
        parameters.append(parameter.value)

        while self.current().value.lower() in {"and", ","}:

            self.advance()

            parameter = self.expect_identifier(
                "Expected function parameter"
            )
            parameters.append(parameter.value)

        if len(parameters) != len(set(parameters)):
            raise ParserError(
                f"Duplicate parameter in function '{name.value}'"
            )

        self.skip_newlines()
        body = []

        while (
            self.current().type != "EOF"
            and self.current().value.lower() != "end"
        ):
            body.append(self.parse_statement())
            self.skip_newlines()

        self.expect("end")

        return FunctionDefinition(
            name.value, parameters, body
        )

    def parse_return(self):

        self.expect("give")
        return ReturnStatement(self.parse_expression())

    # ------------------------------------------------
    # EXPRESSION PARSER WITH OPERATOR PRECEDENCE
    # ------------------------------------------------

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):

        left = self.parse_and()

        while self.current().value.lower() == "or":

            operator = self.advance().value.lower()
            right = self.parse_and()

            left = BinaryExpression(left, operator, right)

        return left

    def parse_and(self):

        left = self.parse_not()

        while self.current().value.lower() == "and":

            operator = self.advance().value.lower()
            right = self.parse_not()

            left = BinaryExpression(left, operator, right)

        return left

    def parse_not(self):

        if self.current().value.lower() == "not":

            operator = self.advance().value.lower()
            operand = self.parse_not()

            return UnaryExpression(operator, operand)

        return self.parse_comparison()

    def parse_comparison(self):

        left = self.parse_additive()

        comparison_operators = {
            "==", "!=", ">", "<", ">=", "<="
        }

        while self.current().value in comparison_operators:

            operator = self.advance().value
            right = self.parse_additive()

            left = BinaryExpression(left, operator, right)

        return left

    def parse_additive(self):

        left = self.parse_multiplicative()

        while self.current().value in {"+", "-"}:

            operator = self.advance().value
            right = self.parse_multiplicative()

            left = BinaryExpression(left, operator, right)

        return left

    def parse_multiplicative(self):

        left = self.parse_unary()

        while self.current().value in {"*", "/", "%"}:

            operator = self.advance().value
            right = self.parse_unary()

            left = BinaryExpression(left, operator, right)

        return left

    def parse_unary(self):

        if self.current().value in {"-", "+"}:

            operator = self.advance().value
            operand = self.parse_unary()

            return UnaryExpression(operator, operand)

        return self.parse_primary()

    def parse_primary(self):

        token = self.advance()

        if token.type == "NUMBER":

            value = (
                float(token.value)
                if "." in token.value
                else int(token.value)
            )

            return Literal(value)

        if token.type == "STRING":
            return Literal(token.value[1:-1])

        if token.value.lower() == "true":
            return Literal(True)

        if token.value.lower() == "false":
            return Literal(False)

        # Parenthesized expression.
        if token.value == "(":

            expression = self.parse_expression()
            self.expect(")")

            return expression

        # Array literal.
        if token.value == "[":

            elements = []

            if self.current().value != "]":

                elements.append(self.parse_expression())

                while self.current().value == ",":

                    self.advance()
                    elements.append(self.parse_expression())

            self.expect("]")

            return ArrayLiteral(elements)

        if token.type == "IDENTIFIER":

            # Function call.
            if self.current().value == "(":

                self.advance()
                arguments = []

                if self.current().value != ")":

                    arguments.append(self.parse_expression())

                    while self.current().value == ",":

                        self.advance()
                        arguments.append(self.parse_expression())

                self.expect(")")

                return FunctionCall(token.value, arguments)

            # Array access.
            if self.current().value.lower() == "at":

                self.advance()
                index = self.parse_expression()

                return ArrayAccess(token.value, index)

            return Variable(token.value)

        raise ParserError(
            f"Invalid expression at line {token.line}"
        )


def main():

    with open(
        "examples/lexer_test.rbl",
        encoding="utf-8-sig"
    ) as file:
        source = file.read()

    tokens = tokenize(source)
    parser = Parser(tokens)
    program = parser.parse()

    print("\nRB PARSER OUTPUT")
    print("=" * 45)
    print(program)
    print("=" * 45)
    print("Parsing completed successfully.")


if __name__ == "__main__":
    main()
