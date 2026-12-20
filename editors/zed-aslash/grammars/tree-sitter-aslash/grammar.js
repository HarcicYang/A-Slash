/**
 * @file Tree-sitter grammar for A\ (A-Slash) (.403)
 * @author HarcicYang
 * @license LicenseRef-MITNC-1.0
 */

/// <reference types="tree-sitter-cli/dsl" />
// @ts-check

module.exports = grammar({
  name: "aslash",

  extras: ($) => [/[ \t\r\n\u200b]/],

  word: ($) => $.identifier,

  rules: {
    source_file: ($) => repeat($._statement),

    _statement: ($) =>
      choice(
        $.pragma,
        $.ignored_comment,
        $.praise_comment,
        $.executable_comment,
        $.annotation,
        $.import_statement,
        $.function_definition,
        $.for_statement,
        $.while_statement,
        $.if_statement,
        $.spellcard_statement,
        $.let_statement,
        $.const_statement,
        $.rebrand_statement,
        $.transition_statement,
        $.return_statement,
        $.break_statement,
        $.continue_statement,
        $.drop_statement,
        $.panic_statement,
        $.print_statement,
        $.assignment_statement,
        $.expression_statement,
      ),

    pragma: (_) => token(seq("#pragma", /[^\n]*/)),

    ignored_comment: (_) => token(prec(3, seq("// sorry, please ignore:", /[^\n]*/))),

    praise_comment: (_) => token(prec(2, seq("// praise:", /[^\n]*/))),

    executable_comment: (_) => token(prec(1, seq("//", /[^\n]*/))),

    annotation: ($) => seq("#[", field("name", /[^\]]+/), "]"),

    terminator: (_) => choice("!!!", "...", "!", "?", ";"),

    import_statement: ($) =>
      prec.right(
        seq(
          "import",
          field("source", choice($.package_path, $.string, $.identifier)),
          optional($.terminator),
        ),
      ),

    package_path: (_) => token(seq("@", /[A-Za-z0-9_.-]+/, "/", /[A-Za-z0-9_.-]+/)),

    function_definition: ($) =>
      seq(
        optional("async"),
        "fn",
        field("name", $.identifier),
        "(",
        optional($.parameter_list),
        ")",
        optional(seq("->", field("return_type", $.type_expr))),
        field("body", $.block),
      ),

    parameter_list: ($) => seq($.parameter, repeat(seq(",", $.parameter)), optional(",")),

    parameter: ($) => seq(field("name", $.identifier), optional(seq(":", field("type", $.type_expr)))),

    type_expr: ($) =>
      seq(
        choice($.builtin_type, $.identifier),
        optional(seq("<", $.type_expr, repeat(seq(",", $.type_expr)), ">")),
      ),

    builtin_type: (_) => choice("i64", "f64", "str", "bool", "arr", "any"),

    block: ($) => seq("{", repeat($._statement), "}"),

    if_statement: ($) =>
      prec.right(
        seq(
          "if",
          field("condition", $._expression),
          field("consequence", $.block),
          optional(seq("else", field("alternative", $.block))),
        ),
      ),

    while_statement: ($) => seq("while", field("condition", $._expression), field("body", $.block)),

    for_statement: ($) =>
      seq(
        "for",
        field("variable", $.identifier),
        "in",
        field("iterable", $._expression),
        field("body", $.block),
      ),

    spellcard_statement: ($) =>
      prec.right(
        seq(
          "SpellCard",
          field("body", $.block),
          optional(seq("catch", field("handler", $.block))),
        ),
      ),

    assign_operator: (_) => choice("====", "===", "=="),

    let_statement: ($) =>
      prec.right(
        seq(
          "let",
          "mut",
          field("name", $.identifier),
          optional(seq(":", field("type", $.type_expr))),
          field("operator", $.assign_operator),
          field("value", $._expression),
          optional($.terminator),
        ),
      ),

    const_statement: ($) =>
      prec.right(
        seq(
          "const",
          field("name", $.identifier),
          optional(seq(":", field("type", $.type_expr))),
          field("operator", $.assign_operator),
          field("value", $._expression),
          optional($.terminator),
        ),
      ),

    rebrand_statement: ($) =>
      prec.right(seq("rebrand", field("old", $.identifier), "->", field("new", $.identifier), optional($.terminator))),

    transition_statement: ($) =>
      prec.right(
        seq("transition", field("old", $.identifier), "->", field("new", $.identifier), optional($.terminator)),
      ),

    return_statement: ($) =>
      prec.right(seq("return", optional(field("value", $._expression)), optional($.terminator))),

    break_statement: ($) => prec.right(seq("break", optional($.terminator))),

    continue_statement: ($) => prec.right(seq("continue", optional($.terminator))),

    drop_statement: ($) =>
      prec.right(seq(optional("await"), "drop", "(", field("target", $.identifier), ")", optional($.terminator))),

    panic_statement: ($) =>
      prec.right(
        seq(
          choice("panic!", "panic"),
          "(",
          optional(field("message", $._expression)),
          ")",
          optional($.terminator),
        ),
      ),

    print_statement: ($) =>
      prec.right(
        seq(
          optional("await"),
          "print",
          "(",
          optional(field("value", $._expression)),
          ")",
          optional($.terminator),
        ),
      ),

    assignment_statement: ($) =>
      prec.right(
        2,
        seq(
          field("target", choice($.index_expression, $.boolean, $.identifier)),
          field("operator", $.assign_operator),
          field("value", $._expression),
          optional($.terminator),
        ),
      ),

    expression_statement: ($) => prec(-1, seq($._expression, $.terminator)),

    _expression: ($) =>
      choice(
        $.await_expression,
        $.unary_expression,
        $.binary_expression,
        $.call_expression,
        $.index_expression,
        $.parenthesized_expression,
        $.array,
        $.string,
        $.number,
        $.boolean,
        $.null,
        $.identifier,
      ),

    await_expression: ($) => prec.right(7, seq("await", $._expression)),

    unary_expression: ($) =>
      choice(
        prec.right(6, seq("not", $._expression)),
        prec.right(6, seq("-", $._expression)),
      ),

    binary_expression: ($) =>
      choice(
        prec.left(1, seq($._expression, choice("or", "||"), $._expression)),
        prec.left(2, seq($._expression, choice("and", "&&"), $._expression)),
        prec.left(3, seq($._expression, choice("=", "!=", "<=", ">=", "<", ">"), $._expression)),
        prec.left(4, seq($._expression, choice("+", "-"), $._expression)),
        prec.left(5, seq($._expression, choice("//", "*", "/", "%"), $._expression)),
      ),

    call_expression: ($) =>
      prec(
        8,
        seq(
          field("function", choice($.builtin_function, $.identifier)),
          "(",
          optional($.argument_list),
          ")",
        ),
      ),

    argument_list: ($) => seq($._expression, repeat(seq(",", $._expression)), optional(",")),

    index_expression: ($) =>
      prec(8, seq(field("object", $.identifier), "[", field("index", $._expression), "]")),

    parenthesized_expression: ($) => seq("(", $._expression, ")"),

    array: ($) => seq("[", optional($.argument_list), "]"),

    string: (_) =>
      choice(
        token(seq('"', repeat(choice(/[^"\\\n]/, seq("\\", /./))), '"')),
        token(seq("'", repeat(choice(/[^'\\\n]/, seq("\\", /./))), "'")),
      ),

    number: (_) => token(/\d+(\.\d+)?/),

    boolean: (_) => choice("true", "false", "maybe", "later", "works_on_my_machine"),

    null: (_) => "null",

    builtin_function: (_) =>
      choice(
        "len",
        "str",
        "int",
        "float",
        "abs",
        "floor",
        "ceil",
        "min",
        "max",
        "typeof",
        "range",
        "push",
        "pop",
        "cmp_lt",
        "cmp_le",
        "cmp_gt",
        "cmp_ge",
        "cmp_eq",
        "input",
        "homo",
        "split",
        "join",
        "trim",
        "lstrip",
        "rstrip",
        "startswith",
        "endswith",
        "contains",
        "index_of",
        "substr",
        "replace",
        "lower",
        "upper",
        "map_new",
        "map_get",
        "map_set",
        "map_has",
        "map_keys",
        "json_dumps",
        "json_dumps_canonical",
        "sha256",
        "env_get",
        "path_name",
        "path_parent",
        "read_file",
        "write_sandbox_artifact",
      ),

    identifier: (_) => /[A-Za-z_][A-Za-z0-9_]*/,
  },
});
