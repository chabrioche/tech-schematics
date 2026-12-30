# Contributing

Thank you for your help! Simple English is fine.

## Principles

- **An example, not a generator.**
  The skill gives an agent a complete schematic to adapt. It has no script, no tool and no dependency, and it
  must stay so.
- **One file is enough.**
  A schematic is self-contained: its style and its symbols are inside. It loads no script, no font and no image.
- **One style.**
  Every file has the same style block, the one of the
  [style guide](skills/tech-schematics/references/style-guide.md). An element never sets its own colour, width or
  font.
- **Two files, one drawing.**
  Each example is an `.svg` file and an `.html` file that holds the same `<svg>` element.
- **True before pretty.**
  An example is copied many times, so a fault in it is copied too. A circuit must work and a timing diagram must
  follow its protocol.
- **Short for small models.**
  `SKILL.md` stays under 170 lines. The details go in the reference of each type.

## Layout

```
skills/tech-schematics/        # The skill: this folder alone is enough for an agent
  SKILL.md                     # When to use it, the table of types, the steps and the rules for every type
  LICENSE.txt                  # MIT license
  references/
    style-guide.md             # The style block, the classes, how to write a quantity
    symbols.md                 # Every symbol: its definition and its pins
    type-circuit.md            # Circuits: layout, labels, anti-patterns, check list
    type-timing.md             # Timing diagrams: grid, rules, parameters, check list
  assets/
    template.svg, .html        # The style and every symbol, and no drawing
    symbols.svg, .html         # A picture of every symbol
    example-<type>-<subject>   # One complete example for each type, as .svg and .html
plugin.json                    # The plugin, in the Agent Plugins format: Codex, Cursor, Copilot, Mistral Vibe
.claude-plugin/                # The plugin and its marketplace for Claude Code
.agents/plugins/               # The marketplace for Codex
gemini-extension.json          # The extension for Gemini CLI
package.json, hooks/           # The plugin for OpenCode, and the hook of Claude Code that gives the rule
FIGURES.md                     # The rule that tells an agent when to use the skill, given to each session
docs/install.md                # How to install the skill in each agent
docs/images/                   # The images of the README
tests/test_assets.py           # The checks of the files of the skill
tests/test_plugin.py           # The checks of the files of the plugin
.github/                       # Tests on GitHub, issue forms and pull request template
```

## Tests

Python 3.11 or later is required. The tests use the standard library only.

```sh
python3 -m unittest discover -s tests -v
```

They check that each `.html` file has its `.svg` file with the same drawing, that every file is well formed and
loads nothing, that every file has the style block of the style guide, that every symbol used is defined, and
that `SKILL.md` links to files that exist.

The tests do not look at the drawing. Open each file that you changed in a browser, and add an image of it to
your pull request.

## Rules

- Write everything in English: files, comments, commits and pull requests.
- Change the style in the style guide first, then copy the block into every file of `assets/`.
- Change a symbol in `symbols.md` first, then in `template.svg` and in every example that uses it.
- Use only names, values and part numbers that are free to share. Do not copy a figure from a datasheet.
- Do not add a script, a build step or a dependency to the skill.
- The plugin files only point to the skill: they add no tool, no command and no server. When the skill changes,
  raise the version in `plugin.json`, `gemini-extension.json` and `package.json`, with the same value in the three.

## Adding a type

A type is a kind of schematic: a register map, a state machine, a block diagram.
Open an issue first, with the form "New type", to agree on what it covers. A type comes with four things:

1. `references/type-<type>.md`, with the same sections as the other types: best for, layout, how to draw,
   anti-patterns, check list, example.
2. One complete example: `assets/example-<type>-<subject>.svg` and `.html`.
3. The symbols that it needs, in `symbols.md` and in `template.svg`.
4. One row in the table of `SKILL.md`, and one cell in the table of schematics of the README.

## Proposing a change

`main` is protected: every change goes through a pull request, and the tests must pass.

1. Create a branch from `main`.
2. Keep the change to one topic.
3. Open a pull request that says what changes and why, with an image of each schematic that changed.

By taking part in this project, you agree to follow its [code of conduct](CODE_OF_CONDUCT.md).
