
# RB Language
## Rule Breaker Language
### Language Specification v0.1.0

## 1. Philosophy

RB is a general-purpose programming language
designed to reduce traditional syntax restrictions.

Students must write their own programming logic.

RB automatically handles flexible formatting,
spaces and optional syntax symbols.

No AI or external API is required.

## 2. Basic Rules

- Semicolons are optional.
- Curly brackets are not mandatory.
- Parentheses are optional around conditions.
- Indentation is not mandatory.
- Spaces around operators are flexible.
- Keywords are case-insensitive.
- The keyword `end` closes a programming block.
- Newlines separate instructions.
- Student logic must not be automatically changed.

## 3. Initial Keywords

Variables:
- keep
- change

Input and output:
- take
- show

Conditions:
- if
- otherwise

Loops:
- repeat
- while
- from
- to
- stop
- skip

Functions:
- define
- give

Block:
- end

## 4. Variables

keep age = 20
keep name = "Rama"
keep marks = 85.5
keep passed = true

## 5. Input and Output

take age
show age
show "Hello"

## 6. Conditions

if age >= 18
    show "Eligible"
otherwise
    show "Not eligible"
end

## 7. Loops

repeat i from 1 to 10
    show i
end

repeat while i <= 10
    show i
    change i = i + 1
end

## 8. Arrays

keep marks = [80, 90, 75, 85]

show marks
show marks at 2

change marks at 2 to 95

Array indexing starts at zero.

## 9. Functions

define add with a and b
    give a + b
end

show add(10, 20)

## 10. Operators

Arithmetic:
+ - * / %

Comparison:
== != > < >= <=

Logical:
and or not

## 11. Execution

RB source files use the .rbl extension.

Example:

rb run program.rbl

## 12. Compiler Architecture

1. Syntax Normalizer
2. Lexer
3. Parser
4. Abstract Syntax Tree
5. Semantic Validator
6. RB Compiler
7. RB Virtual Machine

## 13. Important Restrictions

RB must not silently change the student's
programming logic.

Ambiguous or incomplete instructions
must produce meaningful errors.

Execution must be deterministic for
deterministic operations.
