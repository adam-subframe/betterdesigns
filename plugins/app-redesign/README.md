# App Redesign

Redesign an existing app or website that works but looks generic, dated or AI-made. Finds what makes it look that way, shows new design directions that reflect your taste before changing your code, then applies the one you pick screen by screen, keeping your features and content. Works with React, Vue, Tailwind, or plain HTML and CSS.

## Try asking

- "My app works but it looks AI-made. Show me a few new directions."
- "Why does my website look dated?"
- "Redesign our company website, but keep our content."

## What's inside

| Skill | What it does |
| --- | --- |
| **app-redesign** | Redesign an existing app or web app that works but looks generic, dated or AI-made, without losing features. Shows new directions that reflect your taste before any code changes, then applies the chosen one screen by screen. |
| **website-redesign** | Redesign an existing website that looks dated, generic or template-made, keeping its content and pages. Shows new directions that reflect your taste before changing the site. |
| **design-audit** | Find out why an app or website looks generic, dated, inconsistent or AI-generated, with evidence for each cause and what to fix first. |

You see the design first. Your app or website changes only after you say yes. The plugin contains no scripts.

## Install

Add it from the plugin directory in Claude, or in Claude Code:

```
/plugin install app-redesign --marketplace betterdesignsai/betterdesigns
```

## How it uses Subframe

New designs are made in [Subframe](https://subframe.com), a design tool. The plugin includes the Subframe connector, at `https://mcp.subframe.com/mcp`. Claude asks you once to connect it, which needs a Subframe account. It's free to start.

Connecting is optional. If you say no, Claude makes a simple mockup as a web page instead. Reviews, plans and advice don't need it. In Subframe you can compare versions side by side and edit them by hand.

## What it sends

The skills are written instructions. On their own they send nothing to Subframe. Once you connect Subframe, what Claude shares through the connector goes to Subframe, such as your request, page content and images. See Subframe's [privacy policy](https://policies.subframe.com/privacy) and [terms](https://policies.subframe.com/tos).

## Help

For a problem with the plugin, [report it on GitHub](https://github.com/betterdesignsai/betterdesigns/issues). For questions about Subframe, see [its FAQ](https://docs.subframe.com/faq).

Part of [Better Designs](https://github.com/betterdesignsai/betterdesigns). MIT license.
