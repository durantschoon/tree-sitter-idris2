# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `tree-sitter.json` grammar and bindings metadata for modern Tree-sitter tooling and editors.
- VHS-style animated SVG terminal demo (`demo/demo.svg`, `demo/generate-demo.py`) and Charmbracelet VHS tape (`demo/demo.tape`), embedded in `README.md`.
- Consumer usage examples (Rust and Node.js), CI badge, and explicit known-limitations section in `README.md`.
- Parser regeneration check (`npx tree-sitter generate` + `git diff --exit-code src/`), native Node binding build/load check, and Rust query compilation & `.idr`/`.lidr` parse tests in CI.

### Changed
- Upgraded `nan` (`^2.15.0` -> `^2.22.0`) and enabled `"gypfile": true` in `package.json` so `npm install` builds the native Node.js binding on Node 20+.
- Fixed license mismatch in `Cargo.toml` (`MIT` -> `ISC`) and corrected repository URL to `https://github.com/durantschoon/tree-sitter-idris2`.
- Completed `package.json` metadata (`repository`, `homepage`, `bugs`, `files`, `contributors`) and removed unused `typescript-language-server` devDependency.
- Hardened CI to fail on `npm test` errors (removed `|| true`) and run the pinned `tree-sitter-cli` corpus tests directly instead of compiling an unpinned CLI from Cargo.
- Tightened `scripts/test-real-repos.js` to enforce per-file AST `(ERROR` / `(MISSING` ceilings and aligned `docs/syntax-inventory.md` and `docs/DECISIONS.md` (`D009`) with the early-preview baseline.

### Removed
- Leftover root `test.idr` scratch file from the inherited 2022 repository.

## [0.0.1] - 2026-08-30

### Added
- Core Idris 2 syntax grammar (`module`, `import`, type signatures, function definitions, `data ... where`, explicit/implicit dependent binders, lambdas, infix operators, `case` expressions with `impossible` branches, and single/multi-view `with` clauses in explicit and layout forms).
- External C scanner (`src/scanner.c`) for layout-aware `with` clauses and `.lidr` bird-track literate source files.
- Editor queries: `queries/highlights.scm`, `queries/tags.scm`, and `queries/injections.scm`.
- C (`tree-sitter-idris2.pc.in`), Node.js (`binding.gyp`, `bindings/node/`), and Rust (`Cargo.toml`, `bindings/rust/`) bindings.
- 27 Tree-sitter corpus test suites and 3 example files under `examples/`.
- GitHub Actions CI workflow for Linux and macOS.
