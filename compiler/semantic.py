from pathlib import Path

from .ast import (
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
    UnaryExpression,
)


class SemanticError(Exception):
    pass


class SemanticAnalyzer:

    def __init__(self):
        self.errors = []
        self.functions = {}

    def analyze(self, program):

        if not isinstance(program, Program):
            raise SemanticError("Invalid program structure.")

        self.errors = []
        self.functions = {}

        for statement in program.statements:

            if isinstance(statement, FunctionDefinition):

                if statement.name in self.functions:
                    self.errors.append(
                        f"Function '{statement.name}' "
                        "is already defined."
                    )
                else:
                    self.functions[statement.name] = (
                        statement.parameters
                    )

        self.check_statements(program.statements, set())

        if self.errors:
            message = "\n".join(
                f"- {error}" for error in self.errors
            )
            raise SemanticError(
                "Semantic errors found:\n" + message
            )

        return True

    def check_statements(
        self,
        statements,
        variables,
        loop_depth=0,
        function_depth=0
    ):

        for statement in statements:

            if isinstance(statement, VariableDeclaration):

                self.check_expression(statement.value, variables)

                if statement.name in variables:
                    self.errors.append(
                        f"Variable '{statement.name}' "
                        "is already declared."
                    )
                else:
                    variables.add(statement.name)

            elif isinstance(statement, TakeStatement):

                variables.add(statement.name)

            elif isinstance(statement, ChangeStatement):

                if statement.name not in variables:
                    self.errors.append(
                        f"Cannot change '{statement.name}': "
                        "variable has not been declared."
                    )

                self.check_expression(statement.value, variables)

            elif isinstance(statement, ArrayChangeStatement):

                if statement.name not in variables:
                    self.errors.append(
                        f"Cannot update array '{statement.name}': "
                        "variable has not been declared."
                    )

                self.check_expression(statement.index, variables)
                self.check_expression(statement.value, variables)

            elif isinstance(statement, ShowStatement):

                self.check_expression(statement.value, variables)

            elif isinstance(statement, IfStatement):

                self.check_expression(statement.condition, variables)

                self.check_statements(
                    statement.body,
                    set(variables),
                    loop_depth,
                    function_depth
                )

                self.check_statements(
                    statement.otherwise_body,
                    set(variables),
                    loop_depth,
                    function_depth
                )

            elif isinstance(statement, RepeatStatement):

                self.check_expression(statement.start, variables)
                self.check_expression(statement.end, variables)

                loop_variables = set(variables)
                loop_variables.add(statement.name)

                self.check_statements(
                    statement.body,
                    loop_variables,
                    loop_depth + 1,
                    function_depth
                )

            elif isinstance(statement, WhileStatement):

                self.check_expression(statement.condition, variables)

                self.check_statements(
                    statement.body,
                    set(variables),
                    loop_depth + 1,
                    function_depth
                )

            elif isinstance(statement, StopStatement):

                if loop_depth == 0:
                    self.errors.append(
                        "'stop' can only be used inside a loop."
                    )

            elif isinstance(statement, SkipStatement):

                if loop_depth == 0:
                    self.errors.append(
                        "'skip' can only be used inside a loop."
                    )

            elif isinstance(statement, FunctionDefinition):

                function_variables = set(variables)
                function_variables.update(statement.parameters)

                self.check_statements(
                    statement.body,
                    function_variables,
                    0,
                    function_depth + 1
                )

            elif isinstance(statement, ReturnStatement):

                if function_depth == 0:
                    self.errors.append(
                        "'give' can only be used inside a function."
                    )

                self.check_expression(statement.value, variables)

            else:

                self.errors.append(
                    f"Unsupported statement: "
                    f"{type(statement).__name__}"
                )

    def check_expression(self, expression, variables):

        if isinstance(expression, Literal):
            return

        if isinstance(expression, Variable):

            if expression.name not in variables:
                self.errors.append(
                    f"Variable '{expression.name}' "
                    "has not been declared."
                )

        elif isinstance(expression, ArrayLiteral):

            for element in expression.elements:
                self.check_expression(element, variables)

        elif isinstance(expression, ArrayAccess):

            if expression.name not in variables:
                self.errors.append(
                    f"Array '{expression.name}' "
                    "has not been declared."
                )

            self.check_expression(expression.index, variables)

        elif isinstance(expression, BinaryExpression):

            self.check_expression(expression.left, variables)
            self.check_expression(expression.right, variables)

        elif isinstance(expression, UnaryExpression):

            self.check_expression(expression.operand, variables)

        elif isinstance(expression, FunctionCall):

            if expression.name not in self.functions:
                self.errors.append(
                    f"Function '{expression.name}' "
                    "has not been defined."
                )

            else:
                expected = len(self.functions[expression.name])
                actual = len(expression.arguments)

                if expected != actual:
                    self.errors.append(
                        f"Function '{expression.name}' expects "
                        f"{expected} arguments but received {actual}."
                    )

            for argument in expression.arguments:
                self.check_expression(argument, variables)

        else:

            self.errors.append(
                f"Unsupported expression: "
                f"{type(expression).__name__}"
            )


def main():

    from .lexer import tokenize
    from .parser import Parser

    source_path = Path("examples/lexer_test.rbl")
    source = source_path.read_text(encoding="utf-8-sig")

    tokens = tokenize(source)
    parser = Parser(tokens)
    program = parser.parse()

    analyzer = SemanticAnalyzer()

    try:
        analyzer.analyze(program)

        print("\nRB SEMANTIC ANALYSIS")
        print("=============================================")
        print("No semantic errors found!")
        print("Semantic analysis completed successfully.")
        print("=============================================")

    except SemanticError as error:
        print("\nRB SEMANTIC ERROR")
        print("=============================================")
        print(error)
        print("=============================================")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
