# various-skills
Skills for all tastes

## Install a skill

Each skill is a folder containing a `SKILL.md` file (plus optional `references/`). Pick a skill from the list below and use its folder path, for example `productivity/recherche-piscines-paris`.

### Hermes Agent

```sh
# Optional: preview before installing
hermes skills inspect djenvert/various-skills/productivity/recherche-piscines-paris

# Install just this skill
hermes skills install djenvert/various-skills/productivity/recherche-piscines-paris
```

### Codex, Claude Code, Mistral Vibe

These agents load skills from a folder on disk. Copy the whole skill folder (not just `SKILL.md`) into the agent's personal skills folder:

| Agent | Personal skills folder | Docs |
|---|---|---|
| OpenAI Codex | `~/.agents/skills/` | [Agent skills](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Mistral Vibe | `~/.vibe/skills/` or `~/.agents/skills/` | [Skills](https://docs.mistral.ai/vibe/code/cli/skills) |

```sh
git clone --depth 1 https://github.com/djenvert/various-skills.git /tmp/various-skills
mkdir -p ~/.claude/skills   # or ~/.agents/skills, ~/.vibe/skills
cp -R /tmp/various-skills/productivity/recherche-piscines-paris ~/.claude/skills/
```

Restart the agent (or run `/reload` in Vibe) if the skill does not show up.

### Claude (web and desktop apps)

Zip the skill folder so that the archive contains `recherche-piscines-paris/SKILL.md`:

```sh
cd /tmp/various-skills/productivity
zip -r recherche-piscines-paris.zip recherche-piscines-paris
```

Then upload the ZIP in Claude under Customize > Skills (code execution must be enabled). See [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

<!-- skills:start -->
## Skills

### productivity

- [recherche-piscines-paris](productivity/recherche-piscines-paris/) : Use when finding a pool open at a given time near Paris.

<!-- skills:end -->
