from pathlib import Path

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
    UnaryExpression,
)


class RBRuntimeError(Exception):
    pass


class _StopLoop(Exception):
    pass


class _SkipIteration(Exception):
    pass


class _ReturnFunction(Exception):

    def __init__(self, value):
        self.value = value


class RBInterpreter:

    def __init__(self):
        self.variables = {}
        self.functions = {}

    def convert_input(self, value):
        value = value.strip()

        try:
            return int(value)
        except ValueError:
            pass

        try:
            return float(value)
        except ValueError:
            return value

    def run(self, program):

        if not isinstance(program, Program):
            raise RBRuntimeError("Invalid program.")

        for statement in program.statements:

            if isinstance(statement, FunctionDefinition):

                if statement.name in self.functions:
                    raise RBRuntimeError(
                        f"Function '{statement.name}' "
                        "is already defined."
                    )

                self.functions[statement.name] = statement

        self.execute_statements(program.statements)

    def execute_statements(self, statements):

        for statement in statements:

            if isinstance(statement, VariableDeclaration):

                value = self.evaluate(statement.value)
                self.variables[statement.name] = value

            elif isinstance(statement, TakeStatement):

                user_value = input(f"{statement.name}: ")
                self.variables[statement.name] = (
                    self.convert_input(user_value)
                )

            elif isinstance(statement, ChangeStatement):

                if statement.name not in self.variables:
                    raise RBRuntimeError(
                        f"Cannot change '{statement.name}': "
                        "variable has not been declared."
                    )

                value = self.evaluate(statement.value)
                self.variables[statement.name] = value

            elif isinstance(statement, ArrayChangeStatement):

                array = self.get_array(statement.name)
                index = self.get_array_index(
                    statement.index,
                    len(array)
                )

                value = self.evaluate(statement.value)
                array[index] = value

            elif isinstance(statement, ShowStatement):

                value = self.evaluate(statement.value)
                print(value)

            elif isinstance(statement, IfStatement):

                condition = self.evaluate(statement.condition)

                if condition:
                    self.execute_statements(statement.body)
                else:
                    self.execute_statements(
                        statement.otherwise_body
                    )

            elif isinstance(statement, StopStatement):

                raise _StopLoop()

            elif isinstance(statement, SkipStatement):

                raise _SkipIteration()

            elif isinstance(statement, RepeatStatement):

                start = self.evaluate(statement.start)
                end = self.evaluate(statement.end)

                if type(start) is not int or type(end) is not int:
                    raise RBRuntimeError(
                        "Repeat loop start and end must be whole numbers."
                    )

                name = statement.name
                had_previous_value = name in self.variables
                previous_value = self.variables.get(name)

                try:
                    for number in range(start, end + 1):

                        self.variables[name] = number

                        try:
                            self.execute_statements(statement.body)

                        except _SkipIteration:
                            continue

                        except _StopLoop:
                            break

                finally:

                    if had_previous_value:
                        self.variables[name] = previous_value
                    else:
                        self.variables.pop(name, None)

            elif isinstance(statement, WhileStatement):

                while self.evaluate(statement.condition):

                    try:
                        self.execute_statements(statement.body)

                    except _SkipIteration:
                        continue

                    except _StopLoop:
                        break

            elif isinstance(statement, FunctionDefinition):

                continue

            elif isinstance(statement, ReturnStatement):

                value = self.evaluate(statement.value)
                raise _ReturnFunction(value)

            else:

                raise RBRuntimeError(
                    f"Unsupported statement: "
                    f"{type(statement).__name__}"
                )

    def get_array(self, name):

        if name not in self.variables:
            raise RBRuntimeError(
                f"Array '{name}' has not been declared."
            )

        value = self.variables[name]

        if not isinstance(value, list):
            raise RBRuntimeError(
                f"Variable '{name}' is not an array."
            )

        return value

    def get_array_index(self, expression, array_length):

        index = self.evaluate(expression)

        if type(index) is not int:
            raise RBRuntimeError(
                "Array index must be a whole number."
            )

        if index < 0 or index >= array_length:
            raise RBRuntimeError(
                f"Array index {index} is out of range. "
                f"Valid indexes are 0 to {array_length - 1}."
            )

        return index

    def call_function(self, name, arguments):

        if name not in self.functions:
            raise RBRuntimeError(
                f"Function '{name}' has not been defined."
            )

        function = self.functions[name]

        if len(arguments) != len(function.parameters):
            raise RBRuntimeError(
                f"Function '{name}' expects "
                f"{len(function.parameters)} arguments "
                f"but received {len(arguments)}."
            )

        values = [
            self.evaluate(argument)
            for argument in arguments
        ]

        previous_variables = self.variables
        self.variables = dict(previous_variables)

        for parameter, value in zip(function.parameters, values):
            self.variables[parameter] = value

        try:
            self.execute_statements(function.body)

        except _ReturnFunction as result:
            return result.value

        finally:
            self.variables = previous_variables

        return None

    def evaluate(self, expression):

        if isinstance(expression, Literal):
            return expression.value

        if isinstance(expression, Variable):

            if expression.name not in self.variables:
                raise RBRuntimeError(
                    f"Variable '{expression.name}' "
                    "has not been declared."
                )

            return self.variables[expression.name]

        if isinstance(expression, ArrayLiteral):

            return [
                self.evaluate(element)
                for element in expression.elements
            ]

        if isinstance(expression, ArrayAccess):

            array = self.get_array(expression.name)
            index = self.get_array_index(
                expression.index,
                len(array)
            )

            return array[index]

        if isinstance(expression, FunctionCall):

            return self.call_function(
                expression.name,
                expression.arguments
            )

        if isinstance(expression, UnaryExpression):

            operand = self.evaluate(expression.operand)
            operator = expression.operator.lower()

            try:
                if operator == "-":
                    return -operand

                if operator == "+":
                    return +operand

                if operator == "not":
                    return not operand

                raise RBRuntimeError(
                    f"Unsupported unary operator: {operator}"
                )

            except TypeError as error:
                raise RBRuntimeError(
                    f"Invalid unary operation: {error}"
                )

        if isinstance(expression, BinaryExpression):

            left = self.evaluate(expression.left)
            right = self.evaluate(expression.right)
            operator = expression.operator.lower()

            try:
                operations = {
                    "+": lambda: left + right,
                    "-": lambda: left - right,
                    "*": lambda: left * right,
                    "/": lambda: left / right,
                    "%": lambda: left % right,
                    "==": lambda: left == right,
                    "!=": lambda: left != right,
                    ">": lambda: left > right,
                    "<": lambda: left < right,
                    ">=": lambda: left >= right,
                    "<=": lambda: left <= right,
                    "and": lambda: left and right,
                    "or": lambda: left or right,
                }

                if operator not in operations:
                    raise RBRuntimeError(
                        f"Unsupported operator: {operator}"
                    )

                return operations[operator]()

            except ZeroDivisionError:
                raise RBRuntimeError("Division by zero.")

            except TypeError as error:
                raise RBRuntimeError(
                    f"Invalid operation: {error}"
                )

        raise RBRuntimeError(
            f"Unsupported expression: "
            f"{type(expression).__name__}"
        )


def main():

    from compiler.lexer import tokenize
    from compiler.parser import Parser
    from compiler.semantic import SemanticAnalyzer

    source_path = Path("examples/lexer_test.rbl")
    source = source_path.read_text(encoding="utf-8-sig")

    tokens = tokenize(source)
    parser = Parser(tokens)
    program = parser.parse()

    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)

    interpreter = RBInterpreter()

    print("\nRB PROGRAM OUTPUT")
    print("=============================================")

    interpreter.run(program)

    print("=============================================")
    print("RB program executed successfully!")


if __name__ == "__main__":
    main()
