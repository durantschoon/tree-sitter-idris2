const { readdirSync, statSync, readFileSync } = require('node:fs');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const EXAMPLES_DIR = path.join(__dirname, '..', 'examples');

// Ratcheting upper bounds on AST (ERROR / (MISSING nodes per example file.
// These examples include constructs outside the current 0.0.1 syntax subset
// (e.g., `%default total` pragmas, parenthesized function types, type
// applications in constructors, and multiline brace-case formatting) to
// exercise bounded error recovery. Lower these ceilings as grammar coverage grows.
const MAX_ALLOWED_ERRORS = {
  'examples/idris2-prelude/Basics.idr': 7,
  'examples/idris2-json/JSON.idr': 15,
  'examples/idris2-literate/Tutorial.lidr': 1,
};

function findIdrisFiles(dir) {
  const results = [];
  const entries = readdirSync(dir).sort();
  for (const entry of entries) {
    const fullPath = path.join(dir, entry);
    const stat = statSync(fullPath);
    if (stat.isDirectory()) {
      results.push(...findIdrisFiles(fullPath));
    } else if (entry.endsWith('.idr') || entry.endsWith('.lidr')) {
      results.push(fullPath);
    }
  }
  return results;
}

const files = findIdrisFiles(EXAMPLES_DIR);
console.log(`\nTesting ${files.length} Idris 2 example files:`);

let totalLines = 0;
let passedCount = 0;

const cliBin = path.join(__dirname, '..', 'node_modules', '.bin', 'tree-sitter');

for (const file of files) {
  const relPath = path.relative(path.join(__dirname, '..'), file).replace(/\\/g, '/');
  const content = readFileSync(file, 'utf8');
  const lineCount = content.split('\n').length;
  totalLines += lineCount;

  const result = spawnSync(cliBin, ['parse', file], {
    env: process.env,
    encoding: 'utf8',
  });

  if (result.error) {
    console.error(`  ✗ ${relPath} failed to run tree-sitter: ${result.error.message}`);
    continue;
  }

  // Strip the trailing `tree-sitter parse` timing summary line so we count
  // only actual AST (ERROR / (MISSING nodes.
  const astOutput = (result.stdout || '')
    .split('\n')
    .filter((line) => !/\t\d+ ms\t/.test(line))
    .join('\n');

  const hasRoot = astOutput.includes('(module') || astOutput.includes('(literate_comment');
  const errorMatches = astOutput.match(/\((?:ERROR|MISSING)\b/g) || [];
  const errorCount = errorMatches.length;
  const maxErrors = Object.prototype.hasOwnProperty.call(MAX_ALLOWED_ERRORS, relPath)
    ? MAX_ALLOWED_ERRORS[relPath]
    : 0;

  const statusOk = maxErrors === 0 ? result.status === 0 : true;

  if (hasRoot && errorCount <= maxErrors && statusOk) {
    const note = errorCount > 0 ? `, ${errorCount}/${maxErrors} bounded AST error(s)` : ', 0 errors';
    console.log(`  ✓ ${relPath} (${lineCount} lines${note})`);
    passedCount += 1;
  } else {
    console.error(
      `  ✗ ${relPath} failed (exit=${result.status}, ast_errors=${errorCount}, max=${maxErrors})`,
    );
    console.error(astOutput);
  }
}

console.log(`\nExample validation: ${passedCount}/${files.length} passed (${totalLines} lines parsed).\n`);

if (passedCount !== files.length) {
  process.exit(1);
}
