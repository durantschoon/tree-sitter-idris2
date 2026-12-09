# tree-sitter-idris2

[![CI](https://github.com/durantschoon/tree-sitter-idris2/actions/workflows/ci.yml/badge.svg)](https://github.com/durantschoon/tree-sitter-idris2/actions/workflows/ci.yml)

An Idris 2 grammar for [Tree-sitter](https://tree-sitter.github.io/tree-sitter/), providing a maintained syntax foundation for editors and downstream tools such as [Graphify](https://github.com/Graphify-Labs/graphify).

This repository is a maintained continuation of [`gwerbin/tree-sitter-idris2`](https://github.com/gwerbin/tree-sitter-idris2).

> [!NOTE]
> **Status: Paused / On Ice.** Active development on this grammar is paused while evaluating [`kayhide/tree-sitter-idris`](https://github.com/kayhide/tree-sitter-idris) (which already covers broader Idris 2 layout, declaration families, and Python bindings). This repository remains intact with its 27-suite corpus, `.lidr` bird-track + multi-view `with` fixtures, and [Graphify integration design](docs/GRAPHIFY_INTEGRATION.md) if resumed.

![tree-sitter-idris2 feature demo](demo/demo.svg)

## Status

**Early Preview (`0.0.1`)** — core recoverable syntax subset with C, Node.js, and Rust bindings.

### Supported today

- **Modules & Declarations**: `module`, `import`, type signatures, function definitions, line/block/doc comments.
- **Data & Types**: `data ... where` declarations (delimiter-based), explicit/implicit dependent binders, function types, qualified names, holes, literals, symbolic operators.
- **Pattern Matching & Expressions**: Lambdas, infix expressions, `case` expressions (explicit `|` and `{ ... ; ... }` forms), `impossible` branches, single and multi-view `with` clauses (explicit delimiter and indentation layout forms).
- **Literate Idris**: `.lidr` bird-track (`>`) code lines with prose captured as `literate_comment` extras.
- **Editor Queries**: Syntax highlighting (`queries/highlights.scm`), symbol tags (`queries/tags.scm`), and doc-comment injections (`queries/injections.scm`).
- **Bindings & Tests**: C (`tree-sitter-idris2.pc.in`), Node.js, and Rust bindings; 27 corpus test suites and 3 example files under `examples/`.

### Known limitations

This is an early preview grammar and does **not** yet cover full Idris 2 syntax. Major unsupported constructs include:

- `record`, `interface`, `implementation`, `namespace`, `parameters`, `mutual`, and visibility modifiers (`public export`, `private`).
- Layout-sensitive `where`, `do`, `case`, and `data` blocks (beyond layout `with` clauses).
- Pragmas (`%default`, `%foreign`, etc.), fixity declarations / precedence, Unicode identifiers, multiline/interpolated strings, nested block comments, and fenced Markdown literate blocks (` ```idris `).
- Python bindings (planned for downstream consumers).

See [docs/syntax-inventory.md](docs/syntax-inventory.md) for the full node inventory and known gaps.

## Usage

### Rust

Add `tree-sitter-idris2` to your `Cargo.toml` (git dependency until published to crates.io):

```toml
[dependencies]
tree-sitter = "~0.20"
tree-sitter-idris2 = { git = "https://github.com/durantschoon/tree-sitter-idris2" }
```

```rust
let mut parser = tree_sitter::Parser::new();
parser
    .set_language(tree_sitter_idris2::language())
    .expect("Error loading Idris 2 grammar");
let tree = parser.parse("module Main\nmain : Int\nmain = 42\n", None).unwrap();
```

### Node.js

```sh
npm install tree-sitter@^0.20.0 github:durantschoon/tree-sitter-idris2
```

```js
const Parser = require('tree-sitter');
const Idris2 = require('tree-sitter-idris2');

const parser = new Parser();
parser.setLanguage(Idris2);
const tree = parser.parse('module Main\nmain : Int\nmain = 42\n');
```

## Development & Testing

The repository currently pins `tree-sitter-cli` `0.20.6` in `package.json`.

Run the corpus and example test suites:

```sh
npm ci
npm test
```

Regenerate parser sources after editing `grammar.js`:

```sh
npx tree-sitter generate
```

Run Rust binding tests:

```sh
cargo test
```

## Project documents

- [Changelog](CHANGELOG.md) — release history.
- [Syntax inventory](docs/syntax-inventory.md) — supported constructs, AST nodes, and known gaps.
- [Project plan](docs/PROJECT_PLAN.md) — goals, scope, milestones, and definition of done.
- [Graphify integration design](docs/GRAPHIFY_INTEGRATION.md) — proposed extractor contract and upstream PR boundary.
- [Architecture Decision Records](docs/adr/README.md) — ADR index and historical [decision log](docs/DECISIONS.md) (`D001`–`D009`).

## License and provenance

Released under the ISC License. See [LICENSE.txt](LICENSE.txt).
