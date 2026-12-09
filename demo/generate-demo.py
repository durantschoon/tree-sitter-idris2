#!/usr/bin/env python3
"""Generate a VHS-style animated SVG terminal demo for tree-sitter-idris2.

Zero external dependencies (Python 3 stdlib only).
Output: demo/demo.svg
"""

from html import escape
from pathlib import Path

# Catppuccin Mocha palette
BG = "#1e1e2e"
CHROME = "#181825"
BORDER = "#313244"
TEXT = "#cdd6f4"
SUBTEXT = "#a6adc8"
MUTED = "#6c7086"
GREEN = "#a6e3a1"
BLUE = "#89b4fa"
MAUVE = "#cba6f7"
YELLOW = "#f9e2af"
PEACH = "#fab387"
TEAL = "#94e2d5"
PINK = "#f5c2e7"
RED = "#f38ba8"
SKY = "#89dceb"

WIDTH = 860
HEIGHT = 500
TITLE_BAR_H = 38
PAD_X = 24
PAD_Y = 58
LINE_H = 21
CHAR_W = 8.4

# Each scene is (title_label, start_s, end_s, lines)
# Each line is (appear_s, [(text, color, bold_or_italic), ...])
# where bold_or_italic is "", "b", or "i"

SCENES = [
    (
        "1/3  Idris 2 syntax & queries/highlights.scm",
        0.0,
        8.0,
        [
            (0.2, [("$ ", GREEN, "b"), ("cat demo.idr", TEXT, "")]),
            (0.9, [("module ", MAUVE, "b"), ("Demo.Parity", YELLOW, "")]),
            (1.1, [("import ", MAUVE, "b"), ("Prelude.Basics", YELLOW, "")]),
            (1.3, [("", TEXT, "")]),
            (1.5, [("||| Dependent binders, data, case, impossible & layout `with`", MUTED, "i")]),
            (1.8, [("data ", MAUVE, "b"), ("Nat ", YELLOW, ""), (": ", SUBTEXT, ""), ("Type ", YELLOW, ""), ("where", MAUVE, "b")]),
            (2.0, [("  Z ", PEACH, ""), (": ", SUBTEXT, ""), ("Nat", YELLOW, "")]),
            (2.2, [("| ", SKY, ""), ("S ", PEACH, ""), (": ", SUBTEXT, ""), ("Nat ", YELLOW, ""), ("-> ", SKY, ""), ("Nat", YELLOW, "")]),
            (2.4, [("", TEXT, "")]),
            (2.6, [("id ", BLUE, ""), (": ", SUBTEXT, ""), ("{", SUBTEXT, ""), ("a ", PINK, ""), (": ", SUBTEXT, ""), ("Type", YELLOW, ""), ("} ", SUBTEXT, ""), ("-> ", SKY, ""), ("a ", YELLOW, ""), ("-> ", SKY, ""), ("a", YELLOW, "")]),
            (2.8, [("id ", BLUE, ""), ("x ", PINK, ""), ("= ", SKY, ""), ("x", TEXT, "")]),
            (3.0, [("", TEXT, "")]),
            (3.2, [("compare ", BLUE, ""), ("x ", PINK, ""), ("y ", PINK, ""), ("with ", MAUVE, "b"), ("(", SUBTEXT, ""), ("isZero ", BLUE, ""), ("x", TEXT, ""), (") ", SUBTEXT, ""), ("| ", SKY, ""), ("(", SUBTEXT, ""), ("isZero ", BLUE, ""), ("y", TEXT, ""), (")", SUBTEXT, "")]),
            (3.5, [("  compare ", BLUE, ""), ("x ", PINK, ""), ("y ", PINK, ""), ("| ", SKY, ""), ("True ", PEACH, ""), ("| ", SKY, ""), ("True  ", PEACH, ""), ("= ", SKY, ""), ("0", PEACH, "")]),
            (3.8, [("  compare ", BLUE, ""), ("x ", PINK, ""), ("y ", PINK, ""), ("| ", SKY, ""), ("_    ", TEAL, ""), ("| ", SKY, ""), ("_     ", TEAL, ""), ("= ", SKY, ""), ("1", PEACH, "")]),
            (4.1, [("", TEXT, "")]),
            (4.3, [("safeHead ", BLUE, ""), ("xs ", PINK, ""), ("= ", SKY, ""), ("case ", MAUVE, "b"), ("xs ", TEXT, ""), ("of ", MAUVE, "b"), ("{ ", SUBTEXT, ""), ("Nil ", PEACH, ""), ("impossible", MAUVE, "b"), ("; ", SUBTEXT, ""), ("Cons ", PEACH, ""), ("x ", TEXT, ""), ("_ ", TEAL, ""), ("=> ", SKY, ""), ("x ", TEXT, ""), ("}", SUBTEXT, "")]),
            (4.9, [("", TEXT, "")]),
            (5.1, [("✓ ", GREEN, "b"), ("Highlighted via ", SUBTEXT, ""), ("queries/highlights.scm", TEAL, ""), ("  •  Tags via ", SUBTEXT, ""), ("queries/tags.scm", TEAL, "")]),
        ],
    ),
    (
        "2/3  Literate .lidr & structured AST",
        8.0,
        16.0,
        [
            (8.2, [("$ ", GREEN, "b"), ("npx tree-sitter parse literate-prose-and-code.lidr", TEXT, "")]),
            (8.9, [("(", SUBTEXT, ""), ("module", BLUE, "b")]),
            (9.1, [("  (", SUBTEXT, ""), ("literate_comment", MUTED, ""), (")", SUBTEXT, ""), ("            # Literate Module Header", MUTED, "i")]),
            (9.4, [("  (", SUBTEXT, ""), ("declaration", BLUE, ""), ("", TEXT, "")]),
            (9.6, [("    (", SUBTEXT, ""), ("module_declaration", YELLOW, ""), ("", TEXT, "")]),
            (9.8, [("      name: ", PINK, ""), ("(", SUBTEXT, ""), ("module_name ", YELLOW, ""), ("(", SUBTEXT, ""), ("identifier", TEAL, ""), (") (", SUBTEXT, ""), ("identifier", TEAL, ""), ("))))", SUBTEXT, "")]),
            (10.1, [("  (", SUBTEXT, ""), ("literate_comment", MUTED, ""), (")", SUBTEXT, ""), ("            Here is another prose paragraph.", MUTED, "i")]),
            (10.4, [("  (", SUBTEXT, ""), ("declaration", BLUE, ""), ("", TEXT, "")]),
            (10.6, [("    (", SUBTEXT, ""), ("type_signature", YELLOW, ""), ("", TEXT, "")]),
            (10.8, [("      name: ", PINK, ""), ("(", SUBTEXT, ""), ("identifier", TEAL, ""), (")", SUBTEXT, ""), ("           > answer : Int", MUTED, "i")]),
            (11.0, [("      type: ", PINK, ""), ("(", SUBTEXT, ""), ("type ", YELLOW, ""), ("(", SUBTEXT, ""), ("identifier", TEAL, ""), ("))))", SUBTEXT, "")]),
            (11.3, [("  (", SUBTEXT, ""), ("declaration", BLUE, ""), ("", TEXT, "")]),
            (11.5, [("    (", SUBTEXT, ""), ("function_definition", YELLOW, ""), ("", TEXT, "")]),
            (11.7, [("      name: ", PINK, ""), ("(", SUBTEXT, ""), ("identifier", TEAL, ""), (")", SUBTEXT, ""), ("           > answer = 42", MUTED, "i")]),
            (11.9, [("      body: ", PINK, ""), ("(", SUBTEXT, ""), ("expression ", YELLOW, ""), ("(", SUBTEXT, ""), ("integer", PEACH, ""), ("))))", SUBTEXT, "")]),
            (12.2, [("  (", SUBTEXT, ""), ("literate_comment", MUTED, ""), ("))", SUBTEXT, ""), ("           Concluding remarks for the reader.", MUTED, "i")]),
            (12.8, [("", TEXT, "")]),
            (13.0, [("✓ ", GREEN, "b"), ("Bird-track ", SUBTEXT, ""), (">", PEACH, "b"), (" code & prose parsed by external C scanner (", SUBTEXT, ""), ("src/scanner.c", TEAL, ""), (")", SUBTEXT, "")]),
        ],
    ),
    (
        "3/3  Corpus tests, example ratchets & Rust bindings",
        16.0,
        24.0,
        [
            (16.2, [("$ ", GREEN, "b"), ("npm test", TEXT, "")]),
            (16.8, [("  module-import-declarations:   ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("module, import, and declarations", GREEN, "")]),
            (17.1, [("  data-declarations:            ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("data declarations", GREEN, "")]),
            (17.4, [("  dependent-binders:            ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("dependent binders", GREEN, "")]),
            (17.7, [("  impossible-case-branches:     ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("impossible case branches", GREEN, "")]),
            (18.0, [("  multiple-views:               ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("multiple view with clauses", GREEN, "")]),
            (18.3, [("  literate-layout-with:         ", SUBTEXT, ""), ("✓ ", GREEN, "b"), ("literate layout with clauses", GREEN, "")]),
            (18.6, [("  ...                           ", MUTED, ""), ("✓ ", GREEN, "b"), ("27/27 corpus suites passed", GREEN, "b")]),
            (19.0, [("", TEXT, "")]),
            (19.2, [("Testing 3 Idris 2 example files:", TEXT, "")]),
            (19.5, [("  ✓ ", GREEN, "b"), ("examples/idris2-json/JSON.idr       ", TEXT, ""), ("(35 lines, 15/15 bounded AST errors)", MUTED, "")]),
            (19.8, [("  ✓ ", GREEN, "b"), ("examples/idris2-literate/Tutorial.lidr ", TEXT, ""), ("(33 lines, 1/1 bounded AST error)", MUTED, "")]),
            (20.1, [("  ✓ ", GREEN, "b"), ("examples/idris2-prelude/Basics.idr  ", TEXT, ""), ("(37 lines, 7/7 bounded AST errors)", MUTED, "")]),
            (20.5, [("", TEXT, "")]),
            (20.7, [("$ ", GREEN, "b"), ("cargo test", TEXT, "")]),
            (21.2, [("  running 1 test  •  test tests::test_can_load_grammar ... ", SUBTEXT, ""), ("ok", GREEN, "b")]),
            (21.6, [("  test result: ", SUBTEXT, ""), ("ok", GREEN, "b"), (". 1 passed; 0 failed  (C, Node.js & Rust bindings ready)", SUBTEXT, "")]),
        ],
    ),
]

TOTAL_S = 24.0


def pct(t: float) -> str:
    return f"{(t / TOTAL_S) * 100:.3f}%"


def render_svg() -> str:
    css_rules = [
        """
    text {
      font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', 'Fira Code', Menlo, Consolas, monospace;
      font-size: 13.5px;
      white-space: pre;
    }
    .b { font-weight: 700; }
    .i { font-style: italic; }
    .title {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 12.5px;
      fill: #a6adc8;
    }
    .badge {
      font-family: ui-monospace, 'SFMono-Regular', Menlo, monospace;
      font-size: 11.5px;
      fill: #89b4fa;
    }
    .cursor {
      animation: blink 1s step-end infinite;
    }
    @keyframes blink {
      0%, 49% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }
    .progress-bar {
      animation: progress 24s linear infinite;
      transform-origin: 0 0;
    }
    @keyframes progress {
      0% { transform: scaleX(0); }
      100% { transform: scaleX(1); }
    }
"""
    ]

    scene_groups = []

    for s_idx, (label, start_s, end_s, lines) in enumerate(SCENES):
        # Scene visibility keyframe
        s_anim = f"scene_{s_idx}"
        fade_in = start_s
        fade_out = end_s - 0.15
        if start_s == 0.0:
            css_rules.append(
                f"""    .{s_anim} {{ animation: {s_anim} {TOTAL_S}s linear infinite; }}
    @keyframes {s_anim} {{
      0% {{ opacity: 1; }}
      {pct(fade_out)} {{ opacity: 1; }}
      {pct(end_s)} {{ opacity: 0; }}
      99.9% {{ opacity: 0; }}
      100% {{ opacity: 1; }}
    }}"""
            )
        else:
            css_rules.append(
                f"""    .{s_anim} {{ opacity: 0; animation: {s_anim} {TOTAL_S}s linear infinite; }}
    @keyframes {s_anim} {{
      0%, {pct(max(0.0, fade_in - 0.05))} {{ opacity: 0; }}
      {pct(fade_in)} {{ opacity: 1; }}
      {pct(fade_out)} {{ opacity: 1; }}
      {pct(min(TOTAL_S, end_s))} {{ opacity: 0; }}
      100% {{ opacity: 0; }}
    }}"""
            )

        line_elems = [
            f'    <text x="{WIDTH - 20}" y="24" text-anchor="end" class="badge">{escape(label)}</text>'
        ]

        for l_idx, (appear_s, spans) in enumerate(lines):
            y = PAD_Y + l_idx * LINE_H
            l_anim = f"s{s_idx}_l{l_idx}"
            before = max(0.0, appear_s - 0.02)
            css_rules.append(
                f"""    .{l_anim} {{ opacity: 0; animation: {l_anim} {TOTAL_S}s linear infinite; }}
    @keyframes {l_anim} {{
      0%, {pct(before)} {{ opacity: 0; }}
      {pct(appear_s)} {{ opacity: 1; }}
      {pct(end_s)} {{ opacity: 1; }}
      100% {{ opacity: 0; }}
    }}"""
            )
            tspan_parts = []
            for content, color, style in spans:
                cls = f' class="{style}"' if style else ""
                tspan_parts.append(
                    f'<tspan fill="{color}"{cls}>{escape(content)}</tspan>'
                )
            line_elems.append(
                f'    <text x="{PAD_X}" y="{y}" class="{l_anim}">{"".join(tspan_parts)}</text>'
            )

        # Prompt + blinking cursor at bottom of scene
        cursor_y = PAD_Y + len(lines) * LINE_H + 4
        line_elems.append(
            f'    <text x="{PAD_X}" y="{cursor_y}"><tspan fill="{GREEN}" class="b">$ </tspan></text>'
        )
        line_elems.append(
            f'    <rect x="{PAD_X + 17}" y="{cursor_y - 12}" width="8" height="15" rx="1" fill="{TEXT}" class="cursor"/>'
        )

        scene_groups.append(
            f'  <g class="{s_anim}">\n' + "\n".join(line_elems) + "\n  </g>"
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="tree-sitter-idris2 feature demo">
  <title>tree-sitter-idris2 — Feature Demo</title>
  <style>
{"".join(css_rules)}
  </style>

  <!-- Terminal Window Frame -->
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <path d="M 12 0.5 H {WIDTH - 12} A 11.5 11.5 0 0 1 {WIDTH - 0.5} 12 V {TITLE_BAR_H} H 0.5 V 12 A 11.5 11.5 0 0 1 12 0.5 Z" fill="{CHROME}"/>
  <line x1="0.5" y1="{TITLE_BAR_H}" x2="{WIDTH - 0.5}" y2="{TITLE_BAR_H}" stroke="{BORDER}" stroke-width="1"/>

  <!-- Traffic-light window controls -->
  <circle cx="22" cy="19" r="6" fill="{RED}"/>
  <circle cx="42" cy="19" r="6" fill="{YELLOW}"/>
  <circle cx="62" cy="19" r="6" fill="{GREEN}"/>
  <text x="{WIDTH // 2}" y="23" text-anchor="middle" class="title">tree-sitter-idris2 — zsh</text>

  <!-- Animated Scenes -->
{chr(10).join(scene_groups)}

  <!-- Subtle loop progress bar -->
  <rect x="0" y="{HEIGHT - 3}" width="{WIDTH}" height="3" fill="{BLUE}" opacity="0.55" class="progress-bar"/>
</svg>
"""
    return svg


def main() -> None:
    out_path = Path(__file__).resolve().parent / "demo.svg"
    out_path.write_text(render_svg(), encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
