# Zed Extension for `A\` (A-Slash)

Syntax highlighting, bracket matching, indentation, symbol outline, and polite line-commenting (`// sorry, please ignore: `) for `.403` (and `.a\`) source files in [Zed](https://zed.dev).

## Install in Zed (Dev Extension)

1. Open Zed (`zeditor`).
2. Press `Ctrl+Shift+P` (or `Cmd+Shift+P`) and run **`zed: install dev extension`**.
3. Select this directory: `editors/zed-aslash`.
4. Open any `.403` file (e.g. `examples/fibonacci.403` or `selfhost/aslashc.403`)!

## Highlights Behavior

- `// sorry, please ignore: ...` → normal muted `@comment` (pressing `Ctrl+/` in Zed inserts this automatically so `A\` won't execute your commented code!)
- `// praise: ...` → doc comment (`@comment.doc`)
- Bare `// ...` → highlighted as `@emphasis.strong` to warn you it will execute at runtime!
- `#pragma i_accept_all_liability`, `#[pinned]`, `====`, `!!!`, `...`, `maybe`, `later`, `SpellCard`, and built-in stdlib functions (`homo`, `cmp_le`, `map_new`, etc.) all have dedicated highlighting.

> **Note**: While `HarcicYang/A-Slash` is private on GitHub, `extension.toml` points `[grammars.aslash]` to the local git repository via `file://`. Once the repository is made public, you can switch `repository` to `"https://github.com/HarcicYang/A-Slash"` and pin `rev` to the commit SHA.
