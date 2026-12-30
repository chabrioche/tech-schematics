"""Checks of the files that make the skill a plugin. Standard library only."""

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "tech-schematics"
REPOSITORY = "chabrioche/tech-schematics"
SKILL = ROOT / "skills" / NAME / "SKILL.md"

# Each file, and the agents that read it.
MANIFESTS = {
    "plugin.json": "Agent Plugins: Codex, Cursor, Copilot, Mistral Vibe",
    ".claude-plugin/plugin.json": "Claude Code",
    ".claude-plugin/marketplace.json": "Claude Code, Copilot",
    ".agents/plugins/marketplace.json": "Codex",
    "gemini-extension.json": "Gemini CLI",
    "package.json": "OpenCode",
}


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class Manifests(unittest.TestCase):
    def test_each_manifest_names_the_plugin(self):
        for name in MANIFESTS:
            with self.subTest(file=name):
                self.assertEqual(load(name)["name"], NAME)

    def test_marketplaces_list_the_plugin_at_the_root(self):
        claude = load(".claude-plugin/marketplace.json")
        self.assertEqual([(p["name"], p["source"]) for p in claude["plugins"]], [(NAME, "./")])
        self.assertIn("name", claude["owner"])
        codex = load(".agents/plugins/marketplace.json")
        self.assertEqual([p["name"] for p in codex["plugins"]], [NAME])
        self.assertEqual(codex["plugins"][0]["source"], {"source": "local", "path": "./"})

    def test_agent_plugin_has_its_schema(self):
        manifest = load("plugin.json")
        self.assertEqual(manifest["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertRegex(manifest["name"], r"^[a-z0-9.-]{1,64}$")

    def test_versions_are_the_same(self):
        versions = {name: load(name)["version"] for name in ("plugin.json", "gemini-extension.json", "package.json")}
        self.assertEqual(len(set(versions.values())), 1, versions)
        # Claude Code follows the commits when its manifest has no version.
        self.assertNotIn("version", load(".claude-plugin/plugin.json"))

    def test_descriptions_are_the_same(self):
        files = ("plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json")
        self.assertEqual(len({load(name)["description"] for name in files}), 1)

    def test_the_skill_is_where_agents_look(self):
        # Every agent finds the skill in skills/<name>/SKILL.md, from the root of the plugin.
        self.assertTrue(SKILL.is_file())
        # A bin/ folder stops the install on claude.ai, and the skill needs no command.
        self.assertFalse((ROOT / "bin").exists())

    def test_the_rule_reaches_each_session(self):
        """FIGURES.md tells the agent when to use the skill. Each plugin that can gives it to the session."""
        rule = (ROOT / "FIGURES.md").read_text(encoding="utf-8")
        self.assertIn(f"`{NAME}`", rule)
        self.assertLessEqual(len(rule), 700, "the rule is in every session: keep it short")
        self.assertEqual(load("gemini-extension.json")["contextFileName"], "FIGURES.md")
        hooks = load("hooks/hooks.json")["hooks"]
        self.assertEqual(set(hooks), {"SessionStart"})
        commands = [h["command"] for entry in hooks["SessionStart"] for h in entry["hooks"]]
        self.assertEqual(commands, ['cat "${CLAUDE_PLUGIN_ROOT}/FIGURES.md"'])
        self.assertIn("FIGURES.md", (ROOT / "docs/install.md").read_text(encoding="utf-8"))

    def test_the_description_says_when_to_use_the_skill(self):
        header = SKILL.read_text(encoding="utf-8").split("---")[1]
        for words in ("Use it every time", "Use it also when the user does not ask", "instead of Mermaid"):
            self.assertIn(words, header)

    def test_the_documents_install_this_plugin(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8") + (ROOT / "docs/install.md").read_text(encoding="utf-8")
        for line in (
            f"npx skills add {REPOSITORY}",
            f"/plugin install {NAME} --marketplace {REPOSITORY}",
            f"codex plugin marketplace add {REPOSITORY}",
            f"copilot plugin marketplace add {REPOSITORY}",
            f"gemini extensions install https://github.com/{REPOSITORY}",
            f'"plugins": ["github:{REPOSITORY}#main"]',
        ):
            with self.subTest(line=line):
                self.assertIn(line, text)


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class OpenCode(unittest.TestCase):
    def run_plugin(self, script):
        script = "const plugin = (await import(process.argv[1])).default\n" + script
        main = (ROOT / load("package.json")["main"]).as_uri()
        done = subprocess.run(["node", "--input-type=module", "-e", script, main], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)

    def test_opencode_2_gets_the_skill(self):
        skills = self.run_plugin("""
            const skills = {}
            await plugin.setup({
              skill: { transform: async (edit) => edit({ get: (id) => skills[id], add: (s) => skills[s.id] = s }) },
            })
            console.log(JSON.stringify(skills))
        """)
        self.assertEqual(set(skills), {NAME})
        text = SKILL.read_text(encoding="utf-8")
        self.assertEqual(skills[NAME]["path"], str(SKILL))
        self.assertIn(f"\ndescription: {skills[NAME]['description']}\n", text)
        self.assertTrue(text.endswith(skills[NAME]["content"] + "\n"))

    def test_opencode_2_keeps_the_skill_of_the_project(self):
        added = self.run_plugin("""
            const added = []
            await plugin.setup({
              skill: { transform: async (edit) => edit({ get: () => ({}), add: (s) => added.push(s) }) },
            })
            console.log(JSON.stringify(added))
        """)
        self.assertEqual(added, [])

    def test_opencode_1_gets_the_folder_of_skills(self):
        config = self.run_plugin("""
            const config = { skills: { paths: ["/mine"] } }
            await (await plugin.server()).config(config)
            console.log(JSON.stringify(config))
        """)
        self.assertEqual(config["skills"]["paths"], ["/mine", str(ROOT / "skills")])
        self.assertEqual(config["instructions"], [str(ROOT / "FIGURES.md")])


if __name__ == "__main__":
    unittest.main()
