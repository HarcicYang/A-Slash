; Base identifier fallback (overridden by more specific rules below)
(identifier) @variable

; Comments — visually distinguish ignored, praise, and executable comments!
(ignored_comment) @comment
(praise_comment) @comment.doc
(executable_comment) @emphasis.strong

; Legal waiver pragma & contract annotations
(pragma) @preproc
(annotation) @attribute

; Keywords
[
  "import"
  "fn"
  "async"
  "let"
  "mut"
  "const"
  "if"
  "else"
  "while"
  "for"
  "in"
  "return"
  "break"
  "continue"
  "rebrand"
  "transition"
  "SpellCard"
  "catch"
  "await"
  "and"
  "or"
  "not"
] @keyword

; Built-in statement actions & standard library functions
[
  "print"
  "drop"
  "panic"
  "panic!"
] @function.builtin

(builtin_function) @function.builtin

; Function definitions & calls
(function_definition
  name: (identifier) @function)

(call_expression
  function: (identifier) @function)

; Parameters & declarations
(parameter
  name: (identifier) @variable.parameter)

(let_statement
  name: (identifier) @variable)

(const_statement
  name: (identifier) @constant)

(rebrand_statement
  old: (identifier) @variable
  new: (identifier) @constant)

(transition_statement
  old: (identifier) @variable
  new: (identifier) @constant)

(for_statement
  variable: (identifier) @variable)

; Types
(builtin_type) @type.builtin
(type_expr
  (identifier) @type)

; Literals & quantum booleans
(string) @string
(package_path) @string.special
(number) @number
(boolean) @boolean
(null) @constant.builtin

; Operators & emotional terminators
(assign_operator) @operator

[
  "="
  "!="
  "<="
  ">="
  "<"
  ">"
  "+"
  "-"
  "*"
  "/"
  "//"
  "%"
  "&&"
  "||"
  "->"
] @operator

(terminator) @punctuation.special

[
  "("
  ")"
  "["
  "]"
  "{"
  "}"
] @punctuation.bracket

; Keep the entire `#[...]` annotation uniformly highlighted (override `]` bracket rule)
(annotation
  "#[" @attribute
  "]" @attribute)

[
  ","
  ":"
] @punctuation.delimiter
