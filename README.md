# Features skills for coding agents

Skills that hand work to [Features for Mac](https://getfeatures.app/?c=skill-github), the Mac app where one lead coding agent per feature plans the work and starts a track in each repository it touches.

## Send to Features

From a Claude Code or Codex session, say "send this to Features". The agent writes a self-contained prompt, shows it to you, and opens Features' **New feature** window with it, in the product that has your repository (a `features://new` link). Nothing is sent until you press Send in Features, and the link never picks the agent, model or mode.

Needs macOS with [Features for Mac](https://getfeatures.app/download?c=skill-github) (Apple silicon, macOS 14 or later), Python 3 and Git.

### Claude Code

```
/plugin marketplace add conceited-software/features-skills
/plugin install features@features
```

### Codex

Copy the skill into your skills folder, then restart Codex:

```sh
git clone https://github.com/conceited-software/features-skills
mkdir -p ~/.codex/skills && cp -R features-skills/skills/send-to-features ~/.codex/skills/
```

Codex also reads repository skills from `.agents/skills/` (check `/skills` in Codex if it doesn't appear).

### Without an agent

```sh
python3 skills/send-to-features/scripts/send_to_features.py --prompt "Add refunds to the checkout"
```

Install Features with `brew install --cask conceited-software/tap/features` or from [getfeatures.app](https://getfeatures.app/download?c=skill-github).
