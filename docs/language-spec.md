# OldeLang language specification and decision register

Keep this file in sync with section 2.3 of the handbook. Change a default only through the
contract-change process (handbook 5.4) and record the date.

## Fixed by the project proposal

| ID | Decision |
|----|----------|
| F1 | **Statements and blocks.** Statements end with `;`. Blocks use `{ }`. `should` and `whilst` always take a block. |
| F2 | **Types.** number, string, boolean (`aye` / `nay`), list and `naught`. Dynamically typed, lexically scoped; functions are first-class and make closures. |
| F3 | **Keywords (17).** behold be becometh proclaim hearken should otherwise whilst ordain render aye nay naught and or not aside. |
| F4 | **Comments.** `aside` starts a comment that runs to the end of the line. |
| F5 | **Operators, lowest to highest precedence.** `or`, `and`, `==` `!=`, `<` `<=` `>` `>=`, `+` `-`, `*` `/` `%`, unary `not` `-`, call and index. Binary operators are left-associative. |
| F6 | **Built-ins.** `length`, `push`, `pop`. |
| F7 | **Tooling.** Python 3.10+, standard library only, pytest. Source files end in `.olde`. |
| F8 | **Errors.** Lexical, syntax and runtime errors, each with a line number, written in the archaic voice. |

## Defaults (confirmed at the Day-1 meeting unless someone objected)

| ID | Decision | Confirmed on |
|----|----------|--------------|
| D1 | **Numbers** are always Python `float`. Whole values print without `.0` (`3.0` prints as `3`). | ____ |
| D2 | **Truthiness.** Only `naught` and `nay` are false. `0`, `""` and `[]` are true. | ____ |
| D3 | **Equality** never converts types: values of different types are never equal. `naught == naught` is true. Lists are equal when same length and all elements equal. | ____ |
| D4 | **Type rules.** `+` takes two numbers or two strings. `- * / %` and `< <= > >=` take numbers only. Unary `-` takes a number. `not` takes anything. Anything else is a runtime error. | ____ |
| D5 | **Division or modulo by zero** is a runtime error. | ____ |
| D6 | **`and` / `or`** short-circuit and return one of their operands (not necessarily `aye`/`nay`). | ____ |
| D7 | **Strings** use double quotes, may span lines, and have no escape sequences in the baseline. | ____ |
| D8 | **Variables.** `behold` defines a name in the current scope; redeclaring is allowed. Assigning to a name that was never declared is a runtime error. | ____ |
| D9 | **`becometh` is a statement**, not an expression. Targets: a variable or a list element (`xs[0] becometh 1;`). No chained assignment. | ____ |
| D10 | **`hearken x;`** needs `x` already declared. It stores the line read (no newline) as a string, or `naught` at end of input. | ____ |
| D11 | **Calls.** Wrong argument count and calling a non-callable are runtime errors. An `ordain` with no `render` gives `naught`. At most 255 parameters or arguments. | ____ |
| D12 | **`render` outside an `ordain`** is a syntax error (the parser tracks function depth). | ____ |
| D13 | **Printing.** `naught`, `aye`, `nay`; lists as `[1, 2, "a"]` (strings quoted inside lists, bare at top level); functions as `<ordain name>`, built-ins as `<native name>`. | ____ |
| D14 | **Lists** are zero-based. An index must be a whole number inside the list, else a runtime error. `length` accepts a list or a string. `push(xs, v)` returns `naught`. `pop(xs)` removes and returns the last element (error if empty). | ____ |
| D15 | **Recursion.** The interpreter enforces a call-depth limit and raises a runtime error instead of letting Python crash. | ____ |
| D16 | **Error handling.** The parser recovers at statement boundaries and reports every syntax error in one run. A missing-delimiter error uses the line of the previous token. A runtime error stops the program; the REPL carries on. Exit codes: 64 usage, 65 syntax, 70 runtime. | ____ |
| D17 | **Not in the baseline:** `for`, `break`/`continue`, classes, string escapes, an `else if` keyword (nest `otherwise { should ... }`), string indexing, modules. | ____ |
| D18 | **Name lookup** walks the environment chain at run time. The resolver (book Ch. 11) is a Week 7 hardening task. | ____ |

## Grammar

See `docs/grammar.md` (Parser owner) and handbook section 2.2.
