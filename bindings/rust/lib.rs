//! This crate provides idris2 language support for the [tree-sitter][] parsing library.
//!
//! Typically, you will use the [language][language func] function to add this language to a
//! tree-sitter [Parser][], and then use the parser to parse some code:
//!
//! ```
//! let code = "";
//! let mut parser = tree_sitter::Parser::new();
//! parser.set_language(tree_sitter_idris2::language()).expect("Error loading idris2 grammar");
//! let tree = parser.parse(code, None).unwrap();
//! ```
//!
//! [Language]: https://docs.rs/tree-sitter/*/tree_sitter/struct.Language.html
//! [language func]: fn.language.html
//! [Parser]: https://docs.rs/tree-sitter/*/tree_sitter/struct.Parser.html
//! [tree-sitter]: https://tree-sitter.github.io/

use tree_sitter::Language;

extern "C" {
    fn tree_sitter_idris2() -> Language;
}

/// Get the tree-sitter [Language][] for this grammar.
///
/// [Language]: https://docs.rs/tree-sitter/*/tree_sitter/struct.Language.html
pub fn language() -> Language {
    unsafe { tree_sitter_idris2() }
}

/// The content of the [`node-types.json`][] file for this grammar.
///
/// [`node-types.json`]: https://tree-sitter.github.io/tree-sitter/using-parsers#static-node-types
pub const NODE_TYPES: &'static str = include_str!("../../src/node-types.json");

pub const HIGHLIGHTS_QUERY: &'static str = include_str!("../../queries/highlights.scm");
pub const INJECTIONS_QUERY: &'static str = include_str!("../../queries/injections.scm");
pub const TAGS_QUERY: &'static str = include_str!("../../queries/tags.scm");

#[cfg(test)]
mod tests {
    #[test]
    fn test_can_load_grammar() {
        let mut parser = tree_sitter::Parser::new();
        parser
            .set_language(super::language())
            .expect("Error loading idris2 language");

        let source = "module Demo\ncheck x with (isZero x)\n  check x | True = 1\n  check x | _ = 0\n";
        let tree = parser.parse(source, None).unwrap();
        assert!(!tree.root_node().has_error(), "unexpected parse error in layout with");

        let literate = "# Heading\n\n> module Lit\n> val : Int\n> val = 42\n";
        let lit_tree = parser.parse(literate, None).unwrap();
        assert!(!lit_tree.root_node().has_error(), "unexpected parse error in literate bird-track source");
    }

    #[test]
    fn test_queries_compile() {
        let lang = super::language();
        tree_sitter::Query::new(lang, super::HIGHLIGHTS_QUERY)
            .expect("HIGHLIGHTS_QUERY failed to compile");
        tree_sitter::Query::new(lang, super::INJECTIONS_QUERY)
            .expect("INJECTIONS_QUERY failed to compile");
        tree_sitter::Query::new(lang, super::TAGS_QUERY)
            .expect("TAGS_QUERY failed to compile");
    }
}
