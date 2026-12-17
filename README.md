# Better Designs

We want the world to get better designs using AI.

The goal is one place for the best design skills and plugins, from all over the internet, using any tool.

| Plugin | What it's for | Skills |
| --- | --- | --- |
| [E-Commerce Design](plugins/ecommerce-design) | Design, redesign or review an online store | ecommerce-design, product-page, cart-checkout, ecommerce-review |

## Install in Claude Code

```
/plugin marketplace add betterdesignsai/betterdesigns
/plugin install ecommerce-design@betterdesigns
```

## Working on the plugins

Run `python3 scripts/check.py` before pushing. It checks the files, names, links between skills, and description lengths. Raise `version` in a plugin's `plugin.json` with every release.

MIT license.
