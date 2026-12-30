// OpenCode plugin: adds the tech-schematics skill to each session.
// OpenCode 2 calls setup(), OpenCode 1 calls server().
import { readFileSync } from "node:fs"
import path from "node:path"
import { fileURLToPath } from "node:url"

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..")
const NAME = "tech-schematics"

function skill() {
  const file = path.join(root, "skills", NAME, "SKILL.md")
  const text = readFileSync(file, "utf8").replaceAll("\r\n", "\n")
  const [, header, body] = text.match(/^---\n(.*?)\n---\n(.*)$/s)
  const description = header.match(/^description: (.*)$/m)[1]
  return { id: NAME, name: NAME, description, path: file, content: body.trim() }
}

async function setup(ctx) {
  await ctx.skill.transform((editor) => {
    // A copy of the skill in the project wins.
    if (!editor.get(NAME)) editor.add(skill())
  })
}

const server = async () => ({
  config: async (config) => {
    config.skills = { ...config.skills, paths: [...(config.skills?.paths ?? []), path.join(root, "skills")] }
    // The rule that tells the agent when to use the skill, in every session.
    config.instructions = [...(config.instructions ?? []), path.join(root, "FIGURES.md")]
  },
})

export default { id: NAME, setup, server }
