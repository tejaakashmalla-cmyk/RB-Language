 <div align="center">

# RB Language

### Rule Breaker Language

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=8B5CF6&center=true&vCenter=true&width=650&lines=Write+code+freely.;Think+differently.;Build+your+own+way.)](https://github.com/tejaakashmalla-cmyk/RB-Language)

**A beginner-friendly programming language with readable syntax and flexible formatting.**

[![VS Code Version](https://img.shields.io/visual-studio-marketplace/v/rb-language.rb-language?label=VS%20Code&logo=visualstudiocode)](https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language)
[![Installs](https://img.shields.io/visual-studio-marketplace/i/rb-language.rb-language?logo=visualstudiocode)](https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language)
[![GitHub Stars](https://img.shields.io/github/stars/tejaakashmalla-cmyk/RB-Language?style=social)](https://github.com/tejaakashmalla-cmyk/RB-Language)

[**Install RB for VS Code**](https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language) · [**Explore the Repository**](https://github.com/tejaakashmalla-cmyk/RB-Language)

</div>

---

## What is RB?

**RB stands for Rule Breaker Language.**

RB is an experimental programming language designed to make programming more approachable through readable keywords, flexible syntax, and a beginner-friendly development experience.

The idea behind RB is simple:

> Programming should be about expressing ideas and solving problems, not fighting unnecessary syntax rules.

RB has its own language frontend, runtime, command-line interface, and Visual Studio Code extension.

## Why RB?

RB explores a more flexible approach to writing programs.

- **Readable syntax** — English-inspired keywords.
- **Flexible formatting** — Syntax normalization for consistent interpretation.
- **Simple programming** — Beginner-friendly control flow and expressions.
- **Independent runtime** — Execute RB programs using its own runtime.
- **Developer tools** — A dedicated Visual Studio Code extension.
- **Long-term vision** — Explore frontend development and systems programming capabilities.

## Features

The current implementation includes:

| Feature | RB syntax |
|---|---|
| Variables | `keep`, `change` |
| Input and output | `take`, `show` |
| Conditions | `if`, `otherwise` |
| Counted loops | `repeat ... from ... to` |
| While loops | `repeat while` |
| Loop control | `stop`, `skip` |
| Functions | `define`, `give` |
| Arrays | `[ ]` |
| Array indexing | `at` |
| Logical operators | `and`, `or`, `not` |
| Expressions | Arithmetic, comparisons and precedence |

*RB is under active development. The feature list describes the current implementation, not the complete long-term vision.*

---

## Your First RB Program

Create a file named `hello.rbl`:

```rbl
keep name = "World"

show "Hello, " + name
```

Output:

```text
Hello, World
```

That's RB: simple, readable, and straightforward.

## Explore RB Syntax

### 1. Variables

```rbl
keep name = "Alex"
keep age = 20

change age = 21

show name
show age
```

### 2. Conditions

```rbl
keep age = 20

if age >= 18
    show "Adult"
otherwise
    show "Minor"
end
```

### 3. Loops

```rbl
repeat i from 1 to 5
    show i
end
```

### 4. Functions

```rbl
define add with a and b
    give a + b
end

keep result = add(10, 20)

show result
```

### 5. Arrays

```rbl
keep marks = [80, 90, 75]

change marks at 2 to 95

show marks
show marks at 2
```

---

## Install RB for Visual Studio Code

RB provides a dedicated Visual Studio Code extension for `.rbl` files.

<div align="center">

### <a href="https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language">Install RB Language</a>

<a href="https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language">
  <img src="https://img.shields.io/badge/Install%20from-VS%20Code%20Marketplace-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="Install RB Language">
</a>

</div>

### Extension features

- `.rbl` file recognition.
- RB syntax highlighting.
- Run Current RB File command.
- Check Current RB File command.
- Bundled Windows RB runtime.

**Marketplace:** https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language

## Run RB Programs

### Using the standalone Windows runtime

If the RB runtime is installed and available in your PATH:

```powershell
run hello.rbl
```

Check a program:

```powershell
run check hello.rbl
```

### Using the source code

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run a program:

```powershell
python rb.py run examples/lexer_test.rbl
```

Check a program:

```powershell
python rb.py check examples/lexer_test.rbl
```

Display the version:

```powershell
python rb.py --version
```

---

## Project Architecture

```text
RB-Language/
│
├── compiler/              # Compiler and language frontend
├── runtime/               # RB program execution
├── stdlib/                # Standard library development
├── examples/              # Example RB programs
├── tests/                 # Language tests
├── docs/                  # Documentation
├── studio/                # Future RB Studio development
├── vscode-extension/      # VS Code extension
│
├── rb.py                  # Command-line entry point
├── requirements.txt       # Python dependencies
└── README.md
```

## The Vision Behind RB

RB is being developed with a long-term goal of creating a language that is approachable for beginners while offering room for more advanced programming.

### RB General-Purpose Programming

Explore the ability to create:

- Small standalone programs.
- Command-line utilities.
- Automation tools.
- File-processing applications.
- Data-processing programs.

### RB UI — Frontend Development

A planned native frontend development system inspired by HTML and CSS.

Potential capabilities:

- Page structure and UI elements.
- Typography and styling.
- Layout and positioning.
- Responsive interfaces.
- Animations and transitions.
- Events and interactions.
- Reusable components.

The goal is to let developers create interfaces using RB syntax rather than requiring separate HTML and CSS authoring.

### Systems Programming

A longer-term direction inspired by languages such as C.

Potential areas of exploration:

- Static types.
- Memory management.
- Low-level operations.
- Native compilation.
- More control over program execution.

*These are future design goals, not features currently available in RB.*

---

## Development Roadmap

| Stage | Direction |
|---|---|
| v0.1 | Language foundation and runtime |
| v0.2 | Type system and stronger language fundamentals |
| v0.3 | Modules and standard library |
| v0.4 | Runtime and memory improvements |
| v0.5 | Intermediate representation and bytecode |
| v0.6 | Systems programming capabilities |
| v0.8 | Native compilation exploration |
| v1.0 | Stable language specification |

*This is an indicative roadmap. Features and release targets may change.*

## Project Status

**Current stage: Early development — v0.1**

RB is an experimental project. Its syntax, compiler architecture, runtime, tools, and documentation are evolving.

Feedback, experimentation, testing, and community suggestions will help shape the language.

## Feedback and Contributions

Want to explore RB?

- Try writing `.rbl` programs.
- Test the VS Code extension.
- Explore the source code.
- Report bugs.
- Suggest new features and improvements.

**GitHub Repository:**

https://github.com/tejaakashmalla-cmyk/RB-Language

## License

No software license has been selected yet.

Until a license is added, all rights are reserved by default. Public availability of this repository does not automatically grant permission to reuse, modify, or redistribute its contents.

---

<div align="center">

### RB Language

**Rule Breaker Language**

*Built to explore a different way of programming.*

[GitHub Repository](https://github.com/tejaakashmalla-cmyk/RB-Language) · [VS Code Extension](https://marketplace.visualstudio.com/items?itemName=rb-language.rb-language)

</div>
