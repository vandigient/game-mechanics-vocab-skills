# Game Mechanics Vocabulary Skills

> Domain groupings and mechanic examples inspired by **David Norman** ([@1DavidNorman](https://x.com/1DavidNorman)), [*Game Mechanic Mixer: 500 game mechanics to mix and match*](https://davidnorman.dev/game-mixer/), shared in [his X post](https://x.com/1DavidNorman/status/2137602747817927014). Adapted in turn from the *Game Mechanic Compendium* by James West Jr. ([compendium.tallmove.com](https://compendium.tallmove.com/)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

A portable vocabulary skill for AI coding agents working on game mechanics and systems design. It turns vague requests such as "spice up my game", "give me four mechanics to combine", "the economy feels pointless", or "make turns more interesting" into shared mechanics terms, focused design instructions, and observable checks, across digital, tabletop, and party games.

The skill uses the Agent Skills `SKILL.md` format and relative Markdown references. Its single entry point routes to only the domain guidance a task needs. The references cover 220 terms across 10 mechanics domains, following the Mixer's ten families: time and action structure, space and position, action resolution, chance and risk, resource management, progression and capability, information and hidden state, interaction and exchange, puzzle and pattern, and narrative and choice.

## Use

Load `game-mechanics-vocab` when a design task would benefit from shared mechanics vocabulary or sharper steering. Start with the [routing table](game-mechanics-vocab/SKILL.md#find-the-relevant-terms), then open the matching reference. Each entry includes a plain-language definition, a copy-ready **Say this to an AI** phrase, **Apply** guidance, an observable **Check**, and a **Distinguish** note for close terms. Entries cite related Mixer catalog IDs, such as "Mixer #034", which map to the linked [source material](game-mechanics-vocab/references/source-material.md).

- **Understand a distinction:** "What is the difference between push your luck, risk vs reward, and checkpoint sacrifice?"
- **Spice up a game:** "Suggest four game mechanics from different families that I can combine to spice up my platformer, and explain how they interact."
- **Design a system:** "Design a turn order for my tactics game using alternating activation and interrupts, and tell me how to verify it."

This pack focuses on the rules and systems that make up gameplay: what players do, how outcomes resolve, and how resources, information, and stories change. For player-facing feel and motivation, such as core and meta loops, variable rewards, coyote time, and telegraphing, use [game-vocab-skills](https://github.com/vandigient/game-vocab-skills).

## Install

Extract a release ZIP or clone this repository. Copy the `game-mechanics-vocab` folder into a skills directory recognized by your agent harness. Keep `SKILL.md` and the `references/` folder together. Your harness needs to support the Agent Skills format and allow the entry point to read its linked local references.

Discovery, refresh, and invocation vary by harness. Use that harness's documented method to install and invoke `game-mechanics-vocab`.

### Codex example

Copy the folder to `~/.codex/skills/game-mechanics-vocab`. On Windows, use `%USERPROFILE%\.codex\skills\game-mechanics-vocab`. In Codex, invoke the skill as `$game-mechanics-vocab`.

## Attribution

Thank you to David Norman ([@1DavidNorman](https://x.com/1DavidNorman)) for cataloguing, illustrating, and sharing the [Game Mechanic Mixer](https://davidnorman.dev/game-mixer/), which gathers 500 mechanics from real games into five groups, ten families, and twenty sections. His domain groupings and mechanic examples inspired this pack's structure and vocabulary, and he introduced the Mixer in [his X post](https://x.com/1DavidNorman/status/2137602747817927014).

His guide notes that it is adapted from the [Game Mechanic Compendium](https://compendium.tallmove.com/) by James West Jr., licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Thank you to James West Jr. for that underlying work.

The entries in this pack are original summaries written for agent steering. They do not reproduce David Norman's descriptions, design questions, pairings, prototypes, or artwork, or the Compendium's text. His charts, family sheets, and illustrated cards are linked, not copied, in [source material](game-mechanics-vocab/references/source-material.md). This repository is not affiliated with or endorsed by David Norman or James West Jr.

It follows the structure of sibling packs [game-vocab-skills](https://github.com/vandigient/game-vocab-skills), [design-vocab-skills](https://github.com/vandigient/design-vocab-skills), [problem-solving-vocab-skills](https://github.com/vandigient/problem-solving-vocab-skills), and [3d-animation-vocab-skills](https://github.com/vandigient/3d-animation-vocab-skills). Additional references are listed in [sources and scope](game-mechanics-vocab/references/sources.md).

## Licensing

This repository does not include an open source license. Public visibility does not grant permission to reuse or redistribute these files. The cited posts and references remain the work of their respective authors.
