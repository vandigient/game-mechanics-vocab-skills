---
name: game-mechanics-vocab
description: Use to review gameplay rules, explain game mechanics terms, turn vague design requests ("spice up my game", "give me four mechanics to combine", "the economy feels pointless", "make turns more interesting") into precise mechanics, design instructions, and acceptance checks, or to suggest combinations of about four mechanics from different families. Covers time and action structure, space and position, action resolution, chance and risk, resource management, progression and capability, information and hidden state, interaction and exchange, puzzle and pattern, and narrative and choice.
---

# Game Mechanics Vocabulary

Use the user's design request, symptom, or review note to pick the right terms. For a **definition or comparison**, open the matching reference, find the term heading, and explain the practical difference in plain language. Stop once the question is answered.

For **vague design feedback**, translate the prompt into one to three concrete mechanics before proposing changes. Name the mechanic, say what decision it creates for the player, and give a check that shows whether it works.

| Vague prompt or symptom | First move |
| --- | --- |
| "Spice up my game" or "give me four mechanics to combine" | Follow [Combine mechanics to spice up a game](#combine-mechanics-to-spice-up-a-game). |
| "The economy feels pointless" | Check [Sources and Sinks](references/resource-management.md#sources-and-sinks), [Escalating Costs](references/resource-management.md#escalating-costs), and [Upkeep](references/resource-management.md#upkeep). |
| "Turns feel slow" or "one player waits too long" | Compare [Alternating Activation](references/time-and-action-structure.md#alternating-activation), [Simultaneous Action Selection](references/time-and-action-structure.md#simultaneous-action-selection), and [Action Points](references/time-and-action-structure.md#action-points). |
| "Combat feels all or nothing" | Compare [Degrees of Success](references/action-resolution.md#degrees-of-success) with [Fail Forward](references/action-resolution.md#fail-forward). |
| "Rewards feel random and unfair" | Check [Pseudo-Random Distribution](references/chance-and-risk.md#pseudo-random-distribution), [Pity Timer](references/chance-and-risk.md#pity-timer), and [Duplicate Protection](references/chance-and-risk.md#duplicate-protection). |
| "Death doesn't matter" | Compare [Death Penalty](references/progression-and-capability.md#death-penalty), [Permadeath](references/progression-and-capability.md#permadeath), and [Checkpoint Sacrifice](references/time-and-action-structure.md#checkpoint-sacrifice). |
| "Players have no reason to take risks" | Use [Push Your Luck](references/chance-and-risk.md#push-your-luck), [Risk vs Reward](references/chance-and-risk.md#risk-vs-reward), and [Extraction Point](references/space-and-position.md#extraction-point). |
| "Multiplayer feels lonely" | Consider [Asynchronous Multiplayer](references/interaction-and-exchange.md#asynchronous-multiplayer), [Ghost Data](references/interaction-and-exchange.md#ghost-data), and [Cooperative Play](references/interaction-and-exchange.md#cooperative-play). |
| "Choices don't matter" | Check [Quest Consequences](references/narrative-and-choice.md#quest-consequences), [Route Lock](references/narrative-and-choice.md#route-lock), and [Multiple Endings](references/narrative-and-choice.md#multiple-endings). |
| "Stealth is unreadable" | Check [Line of Sight and Vision Cones](references/information-and-hidden-state.md#line-of-sight-and-vision-cones), [Telegraphing](references/information-and-hidden-state.md#telegraphing), and [Disguise](references/information-and-hidden-state.md#disguise). |
| "The puzzles are just trial and error" | Use [Deduction](references/puzzle-and-pattern.md#deduction), [Constraint Logic Puzzle](references/puzzle-and-pattern.md#constraint-logic-puzzle), and [Undo and Redo](references/time-and-action-structure.md#undo-and-redo). |

## Review a rule

Trace one turn or attempt through the actual rules, code, or play notes. Identify what the player knows, what they can do, and what changes afterward. Separate observations from hypotheses. If the rules are missing, give a diagnostic question or test.

For each finding, cite the relevant rule or location, explain the player impact, and propose the smallest change that preserves the intended challenge. Give a repeatable check and say whether you ran it.

**Example.** A shop sells one permanent upgrade for 12 coins. Each win pays 4 coins. After the third win and purchase, income continues with nothing left to buy. If shopping should stay relevant, try a 4-coin single-use shield. Play two more wins from zero coins. Buying and using one shield should leave 4 coins, while skipping it should leave 8. Then check whether players ever skip the shield. If buying it is automatic, the shop still offers little choice.

## Combine mechanics to spice up a game

When asked for mechanics to add or combine, honor the requested count. If unspecified, start with four.

1. **Learn the game.** Identify the genre, core loop, platform, and what already exists. If the game is unknown, ask once or state the assumption.
2. **Pick from different families.** Choose complementary mechanics from different modules in the routing table, so the combination touches different kinds of decisions, such as time, risk, information, and consequence.
3. **Prefer tension between them.** Favor mechanics that interact, such as a risk mechanic paired with a safety net, or hidden information paired with a social mechanic.
4. **Explain each pick.** For each mechanic, link its entry, cite related Mixer IDs when useful, and say what it changes in this game.
5. **Describe the combination.** Explain how the mechanics interact in one short play scenario, and name one risk or balance concern.
6. **Offer a check.** Give one observable check that shows whether the combination improves the game.

For visual reference, point to the linked family sheets in [source material](references/source-material.md) rather than reproducing them.

## Find the relevant terms

| Domain or question | Read |
| --- | --- |
| Rewinds, time loops, checkpoints, clocks, overtime, quotas, scheduled events, turns, action points, initiative, activation order, simultaneous actions, interrupts, cooldowns, worker placement | [Time and action structure](references/time-and-action-structure.md) |
| Gravity, rotation, grappling, climbing, momentum, perspective, nested spaces, wraparound, terrain shaping, sequence breaking, adjacency, supply lines, shrinking areas, zones of control, cover, area control, extraction | [Space and position](references/space-and-position.md) |
| Dexterity, rhythm, quick-time events, timed hits, aiming, lock-on, combos, skill checks, degrees of success, fail forward, auto-battlers, critical hits, counters, guards, parries, hit locations, morale | [Action resolution](references/action-resolution.md) |
| Loot tables, procedural loot, duplicate protection, pseudo-random distribution, pity timers, rerolls, rubber banding, gacha, push your luck, betting, dice pools, procedural generation, deckbuilding, procs | [Chance and risk](references/chance-and-risk.md) |
| Stamina, ammunition, limited uses, recoverable health, sanity, encumbrance, spoilage, sources and sinks, escalating costs, upkeep, income, loans, markets, needs, conversion, gathering, decay | [Resource management](references/resource-management.md) |
| Point buy, levels, skill trees, capacity upgrades, loadouts, socketing, multiclassing, meta-progression, prestige resets, permadeath, death penalties, achievements, engine building, idle income, tech tiers, New Game Plus | [Progression and capability](references/progression-and-capability.md) |
| Fog of war, vision cones, auto-mapping, telegraphing, outcome previews, scouting, identification, hidden stats, hints, hidden information, bluffing, traitors, secret objectives, limited communication, tells, disguises | [Information and hidden state](references/information-and-hidden-state.md) |
| Trading, negotiation, auctions, alliances, diplomacy, cooperate or defect, drafting, shared pools, gifting, loot distribution, cooperation, team roles, revives, asynchronous play, ghosts, leaderboards, matchmaking, invasions, voting | [Interaction and exchange](references/interaction-and-exchange.md) |
| Deduction, pattern recognition, lock and key, escape rooms, investigation, constraint logic, block pushing, physics puzzles, instruction programming, match-three, cascades, set collection, word building, tile placement | [Puzzle and pattern](references/puzzle-and-pattern.md) |
| Branching dialogue, dialogue wheels, dialogue skill checks, morality, reputation, relationships, player-authored goals, branching narrative, route locks, multiple endings, quest consequences, save awareness, flashbacks, legacy campaigns | [Narrative and choice](references/narrative-and-choice.md) |

## Use the entry

- **Explain:** Give the definition and the nearest useful distinction. A request to define a term does not authorize changing the game.
- **Diagnose:** Adapt **Say this to an AI** to inspect the concrete design. Use **Check** to confirm evidence in play or tests; report what could not be verified.
- **Design or change:** Pick one to three mechanics that fit the problem, or about four when combining across families. Follow the project's genre, engine, and existing systems, and keep deliberate design choices explicit.

## Distinguish similar terms

- **Push your luck vs risk vs reward vs checkpoint sacrifice:** [Push Your Luck](references/chance-and-risk.md#push-your-luck) is a repeated choice to continue and risk accumulated gains. [Risk vs Reward](references/chance-and-risk.md#risk-vs-reward) is the general trade-off between danger and payoff. [Checkpoint Sacrifice](references/time-and-action-structure.md#checkpoint-sacrifice) gives up a safety net for a reward.
- **Permadeath vs death penalty vs roguelike meta-progression:** [Permadeath](references/progression-and-capability.md#permadeath) permanently ends a character or run. A [Death Penalty](references/progression-and-capability.md#death-penalty) costs progress without ending it. [Roguelike Meta-Progression](references/progression-and-capability.md#roguelike-meta-progression) keeps permanent upgrades across runs.
- **Hidden information vs fog of war vs asymmetric information:** [Hidden Information](references/information-and-hidden-state.md#hidden-information) can be unknown to everyone. [Fog of War](references/information-and-hidden-state.md#fog-of-war) limits map knowledge according to exploration and current visibility. [Asymmetric Information](references/information-and-hidden-state.md#asymmetric-information) means players know different things, whether they cooperate or compete.
- **Mechanics vs feel and motivation:** Use this skill for the rules and systems of play. For player-facing feel and motivation, such as core and meta loops, variable rewards, coyote time, input buffering, and telegraphing as readability, see [game-vocab-skills](https://github.com/vandigient/game-vocab-skills).

## Baseline checks

Before declaring a mechanic finished:

1. **The player has agency:** Players can explain the trade-off or demonstrate the timing or precision the rule tests.
2. **Rules hold at the edges:** Limits, resets, ties, and failure cases behave as specified, including mid-state saves where supported.
3. **It fits the combination:** When combined with other mechanics, interactions are intentional, and exploits or dominant strategies have been checked in play.

For attribution and references, see [sources and scope](references/sources.md). For David Norman's linked charts, family sheets, and cards, see [source material](references/source-material.md).
