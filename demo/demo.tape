# Charmbracelet VHS tape for recording a live GIF demo of tree-sitter-idris2
# Run from the repository root:
#   vhs demo/demo.tape

Output demo/demo.gif

Set Shell "bash"
Set FontSize 14
Set Width 960
Set Height 560
Set Padding 20
Set Theme "Catppuccin Mocha"
Set TypingSpeed 40ms

# Scene 1: Show literate Idris 2 example
Type "cat examples/idris2-literate/Tutorial.lidr"
Enter
Sleep 2.5s

# Scene 2: Parse it with tree-sitter to show AST + literate_comment + layout with
Type "clear"
Enter
Type "npx tree-sitter parse examples/idris2-literate/Tutorial.lidr | head -n 28"
Enter
Sleep 3.5s

# Scene 3: Run the full corpus + example test suite
Type "clear"
Enter
Type "npm test"
Enter
Sleep 4s

# Scene 4: Verify Rust binding
Type "cargo test"
Enter
Sleep 3s
