---
name: send-to-features
description: Hand a task to Features for Mac, which runs a lead coding agent per feature across several repositories, each in its own Git worktree. Use when the user asks to send, hand off or queue work "to Features", to start a feature in Features, or to follow up on a pull request there. Opens Features' New feature window with the prompt filled in; the user reviews it and presses Send. macOS only.
license: MIT
compatibility: macOS with Features for Mac installed (getfeatures.app), Python 3 and Git.
---

# Send to Features

[Features](https://getfeatures.app/?c=skill-send-to-features) is a Mac app where one lead agent per feature plans the work and starts a track in each repository the feature touches. This skill hands it a task by opening a `features://new` link: Features shows its **New feature** window with your prompt in it, in the product that has this repository. **Nothing is sent or started until the user presses Send in Features**, and the link never picks an agent, model, mode, branch or worktree.

## When to use it

- The user says "send this to Features", "start a feature for this in Features", "queue this in Features", or similar.
- The work spans several repositories, or should run in its own worktree while this session keeps going.
- A follow-up on a pull request that Features already tracks.

Don't use it to run the work yourself, and don't use it when Features isn't installed (see below).

## Steps

1. **Write a self-contained prompt.** The lead in Features doesn't see this conversation. Say the outcome, the context it needs (files, endpoints, error messages, links), what done looks like, and any constraints. Keep it under 8,000 characters; point to a file in the repository for anything longer. Never put secrets, tokens or credentials in it.
2. **Show the prompt to the user** and ask whether to send it as is, unless they already gave you the exact words.
3. **Open it in Features** from the repository's checkout:

   ```sh
   python3 scripts/send_to_features.py <<'PROMPT'
   <the prompt>
   PROMPT
   ```

   Run it from this skill's folder or give its full path. By default it adds this checkout's GitHub `origin` as `repo`, so Features picks the product with that repository. Use `--repo owner/name` to choose another, `--no-repo` to let Features use its front window's product, or `--pr owner/name/123` (or the pull request's URL) for a follow-up on a pull request. `--print` prints the link without opening it.
4. **Tell the user where it is:** the prompt is waiting in Features' New feature window, and they press Send there after choosing the agent and mode. Don't say the feature has started.

## If it doesn't open

- "Features for Mac doesn't seem to be installed": suggest `brew install --cask conceited-software/tap/features` or the download at https://getfeatures.app/download?c=skill-send-to-features. Features needs a Mac with Apple silicon and macOS 14 or later.
- Features opens without the prompt: the prompt was empty or over 8,000 characters, or the link was cut. Run again with `--print` and check it.
- The wrong product opened: no product in Features has that repository yet. Add the repository to a project in Features, or use `--no-repo`.
