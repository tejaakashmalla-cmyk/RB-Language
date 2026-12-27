from dataclasses import dataclass, field


@dataclass
class Program:
    statements: list = field(default_factory=list)


@dataclass
class VariableDeclaration:
    name: str
    value: object


@dataclass
class ShowStatement:
    value: object


@dataclass
class IfStatement:
    condition: object
    body: list
    otherwise_body: list


@dataclass
class Literal:
    value: object


@dataclass
class Variable:
    name: str


@dataclass
class BinaryExpression:
    left: object
    operator: str
    right: object

@dataclass
class ChangeStatement:
    name: str
    value: object

@dataclass
class TakeStatement:
    name: str

@dataclass
class RepeatStatement:
    name: str
    start: object
    end: object
    body: list

@dataclass
class WhileStatement:
    condition: object
    body: list

@dataclass
class WhileStatement:
    condition: object
    body: list

@dataclass
class StopStatement:
    pass

@dataclass
class SkipStatement:
    pass

@dataclass
class FunctionDefinition:
    name: str
    parameters: list
    body: list

@dataclass
class ReturnStatement:
    value: object

@dataclass
class FunctionCall:
    name: str
    arguments: list


@dataclass
class ArrayLiteral:
    elements: list


@dataclass
class ArrayAccess:
    name: str
    index: object


@dataclass
class ArrayChangeStatement:
    name: str
    index: object
    value: object

@dataclass
class UnaryExpression:
    operator: str
    operand: object
