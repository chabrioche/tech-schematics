# Install

The skill is the folder [`skills/tech-schematics`](../skills/tech-schematics). It follows the
[Agent Skills](https://agentskills.io) format, and the repository is also a plugin for the agents that have plugins.
A plugin adds the skill, and one short rule that tells your agent when to use it. It adds no command, no server and no
hook on your tools.

Choose one way. After the install, start a new session and ask for a schematic.

## When your agent uses the skill

You do not need to name the skill. Your agent reads its description, and loads it when you ask for a diagram, and
when it writes a document that a figure makes clearer.

A small model can forget a skill that you did not ask for. So the plugins for Claude Code, Gemini CLI and OpenCode 1
also give [one short rule](../FIGURES.md) to each session. With another agent, copy this rule into the `AGENTS.md`
file of your project, or the file that your agent reads at the start of a session:

```sh
curl -sL https://raw.githubusercontent.com/chabrioche/tech-schematics/main/FIGURES.md >> AGENTS.md
```

## Any agent

The [skills](https://github.com/vercel-labs/skills) tool copies the skill where your agents read it. It knows more
than 70 agents, and it needs Node.js.

```sh
npx skills add chabrioche/tech-schematics        # In this project. It asks which agents you use.
npx skills add chabrioche/tech-schematics -g     # For you, in every project.
npx skills add chabrioche/tech-schematics -a cursor -a windsurf -y    # For these agents, with no question.
```

- **Update**: `npx skills update tech-schematics`
- **Remove**: `npx skills remove tech-schematics`

Use this way for Cursor, Windsurf, Cline, Zed, Goose and every agent that is not in the list below.

## Claude Code

In a session:

```text
/plugin install tech-schematics --marketplace chabrioche/tech-schematics
```

Or from your shell:

```sh
claude plugin install tech-schematics --marketplace chabrioche/tech-schematics
```

The skill appears as `/tech-schematics:tech-schematics`, and Claude also uses it alone when you ask for a schematic.

- **Update**: `claude plugin update tech-schematics@tech-schematics`. To get the updates alone, run `/plugin`, open the
  Marketplaces tab, select `tech-schematics` and turn auto-update on.
- **Remove**: `claude plugin uninstall tech-schematics@tech-schematics`

## Claude on the web, Claude Desktop and Cowork

Open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), add the marketplace
`chabrioche/tech-schematics`, then add the plugin. Remove it on the same page.

## Codex

```sh
codex plugin marketplace add chabrioche/tech-schematics
codex plugin add tech-schematics@tech-schematics
```

- **Update**: `codex plugin marketplace upgrade`
- **Remove**: `codex plugin remove tech-schematics@tech-schematics`

## GitHub Copilot CLI

```sh
copilot plugin marketplace add chabrioche/tech-schematics
copilot plugin install tech-schematics@tech-schematics
```

- **Update**: `copilot plugin update tech-schematics`
- **Remove**: `copilot plugin uninstall tech-schematics`

## Gemini CLI

```sh
gemini extensions install https://github.com/chabrioche/tech-schematics --auto-update
```

- **Update**: `gemini extensions update tech-schematics`, when you install without `--auto-update`
- **Remove**: `gemini extensions uninstall tech-schematics`

## Mistral Vibe

Vibe loads the plugins of the folder `~/.vibe/plugins`. Use `.vibe/plugins` in a project to install it for this
project only.

```sh
git clone https://github.com/chabrioche/tech-schematics ~/.vibe/plugins/tech-schematics
```

Run `/plugins` in a session to see it.

- **Update**: `git -C ~/.vibe/plugins/tech-schematics pull`, then `/reload-plugins`
- **Remove**: delete the folder

## OpenCode

In the `opencode.json` of your project, with OpenCode 2:

```json
{ "plugins": ["github:chabrioche/tech-schematics#main"] }
```

With OpenCode 1:

```json
{ "plugin": ["tech-schematics@git+https://github.com/chabrioche/tech-schematics.git"] }
```

A copy of the skill in your project wins over the one of the plugin.

- **Update**: with `#main`, OpenCode 2 follows the `main` branch. To choose when it changes, replace `main` with a
  full commit hash. In OpenCode 1, delete its folder in `~/.cache/opencode/packages`, then start again.
- **Remove**: remove the line from `opencode.json`

## By hand

Copy the folder where your agent reads its skills. Most agents read `.agents/skills` in a project.

```sh
git clone https://github.com/chabrioche/tech-schematics.git
cp -r tech-schematics/skills/tech-schematics <your-project>/.agents/skills/     # Most agents
cp -r tech-schematics/skills/tech-schematics <your-project>/.claude/skills/     # Claude Code
```

## What was tested

| Agent | How it was tested |
| --- | --- |
| Claude Code, Codex, Copilot CLI, Gemini CLI, skills | A real install with the tool, from a copy of the repository |
| OpenCode | The tests call the plugin as OpenCode does. No install with OpenCode itself |
| Mistral Vibe, Claude on the web | Written from the documentation. Not tested |

If an install fails, please [open an issue](https://github.com/chabrioche/tech-schematics/issues) with the name and
the version of your agent.
