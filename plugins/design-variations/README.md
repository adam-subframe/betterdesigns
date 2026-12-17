# Design Variations

See several design options and pick the one that reflects your taste. Explores different layouts, styles and visual directions for an app screen, website, landing page or component, so you can compare them before you build. For when the first version looks too generic.

## Try asking

- "Show me three different versions of this screen."
- "I like the header in A and the colors in C. Combine them."
- "Which of these two designs is better, and why?"

## What's inside

| Skill | What it does |
| --- | --- |
| **design-variations** | Create several different design options for an app screen, website, landing page or component, so someone can compare them and pick the one that reflects their taste. |
| **compare-designs** | Compare two or more designs so someone can pick the one that fits their taste. |
| **combine-designs** | Combine the best parts of several designs into one consistent design that reflects your taste. |

You see the design first. Your app or website changes only after you say yes. The plugin contains no scripts.

## Install

Add it from the plugin directory in Claude, or in Claude Code:

```
/plugin install design-variations --marketplace betterdesignsai/betterdesigns
```

## How it uses Subframe

New designs are made in [Subframe](https://subframe.com), a design tool. The plugin includes the Subframe connector, at `https://mcp.subframe.com/mcp`. Claude asks you once to connect it, which needs a Subframe account. It's free to start.

Connecting is optional. If you say no, Claude makes a simple mockup as a web page instead. Reviews, plans and advice don't need it. In Subframe you can compare versions side by side and edit them by hand.

## What it sends

The skills are written instructions. On their own they send nothing to Subframe. Once you connect Subframe, what Claude shares through the connector goes to Subframe, such as your request, page content and images. See Subframe's [privacy policy](https://policies.subframe.com/privacy) and [terms](https://policies.subframe.com/tos).

## Help

For a problem with the plugin, [report it on GitHub](https://github.com/betterdesignsai/betterdesigns/issues). For questions about Subframe, see [its FAQ](https://docs.subframe.com/faq).

Part of [Better Designs](https://github.com/betterdesignsai/betterdesigns). MIT license.
