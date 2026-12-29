# Game Mechanics Vocabulary Skills

A portable vocabulary skill for AI coding agents working on game mechanics and systems design. It turns vague requests such as "spice up my game", "give me four mechanics to combine", "the economy feels pointless", or "make turns more interesting" into shared mechanics terms, focused design instructions, and observable checks, across digital, tabletop, and party games.

Inspired by David Norman’s [Game Mechanic Mixer](https://davidnorman.dev/game-mixer/) and James West Jr.’s [Game Mechanic Compendium](https://compendium.tallmove.com/). See [Attribution](#attribution) for how each contributed.

The [skill](game-mechanics-vocab/SKILL.md) covers **220 terms across 10 mechanics domains**. It loads only the references relevant to a request.

## Use

Load `game-mechanics-vocab` when a design task would benefit from shared mechanics vocabulary or sharper steering. Start with the [routing table](game-mechanics-vocab/SKILL.md#find-the-relevant-terms), then open the matching reference. Each entry includes a plain-language definition, a copy-ready **Say this to an AI** phrase, **Apply** guidance, an observable **Check**, and a **Distinguish** note for close terms. **Related examples** links directly to Norman’s illustrated cards, such as [Mixer #034](https://davidnorman.dev/game-mixer/cards/034.png).

- **Understand a distinction:** "What is the difference between push your luck, risk vs reward, and checkpoint sacrifice?"
- **Spice up a game:** "Suggest four game mechanics from different families that I can combine to spice up my platformer, and explain how they interact."
- **Review a rule:** "Wins pay four coins and the only upgrade costs twelve. When does the shop stop mattering? Give me a playtest."
- **Design a system:** "Design a turn order for my tactics game using alternating activation and interrupts, and tell me how to verify it."

This pack focuses on the rules and systems that make up gameplay: what players do, how outcomes resolve, and how resources, information, and stories change. For player-facing feel and motivation, such as core and meta loops, variable rewards, coyote time, and telegraphing, use [game-vocab-skills](https://github.com/vandigient/game-vocab-skills).

## Install

Extract a release ZIP or clone this repository. Copy the `game-mechanics-vocab` folder into a skills directory recognized by your agent harness. Keep `SKILL.md` and the `references/` folder together. Your harness needs to support the Agent Skills format and allow the entry point to read its linked local references.

Discovery, refresh, and invocation vary by harness. Use that harness's documented method to install and invoke `game-mechanics-vocab`.

### Codex example

Copy the folder to `~/.agents/skills/game-mechanics-vocab`. On Windows, use `%USERPROFILE%\.agents\skills\game-mechanics-vocab`. In Codex, invoke the skill as `$game-mechanics-vocab`.

## Attribution

Thank you to David Norman ([@1DavidNorman](https://x.com/1DavidNorman)) for cataloguing, illustrating, and sharing the [Game Mechanic Mixer](https://davidnorman.dev/game-mixer/), which gathers 500 mechanics from real games into five groups, ten families, and twenty sections. His domain groupings and mechanic examples inspired this pack's structure and vocabulary, and he introduced the Mixer in [his X post](https://x.com/1DavidNorman/status/2137602747817927014).

Norman credits the ten families and 375 examples to James West Jr.’s [Game Mechanic Compendium](https://compendium.tallmove.com/about), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). He added 120 examples from his earlier collection and five further game references.

The entries in this pack are original summaries written for agent steering. They do not reproduce David Norman's descriptions, design questions, pairings, prototypes, or artwork, or the Compendium's text. His charts, family sheets, and illustrated cards are linked, not copied, in [source material](game-mechanics-vocab/references/source-material.md). This repository is not affiliated with or endorsed by David Norman or James West Jr.

It follows the structure of sibling packs [game-vocab-skills](https://github.com/vandigient/game-vocab-skills), [design-vocab-skills](https://github.com/vandigient/design-vocab-skills), [problem-solving-vocab-skills](https://github.com/vandigient/problem-solving-vocab-skills), and [3d-animation-vocab-skills](https://github.com/vandigient/3d-animation-vocab-skills). Additional references are listed in [sources and scope](game-mechanics-vocab/references/sources.md).

## Validate changes

Run `python3 _tools/validate.py` from the repository root to check entry formatting, counts, local links, and Mixer card references offline.

## Licensing

This repository does not include an open source license. Public visibility does not grant permission to reuse or redistribute these files. The cited works retain their own terms, including CC BY 4.0 for the Compendium.
