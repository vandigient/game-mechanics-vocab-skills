# Chance and Risk

How randomness is generated, shaped, and turned into decisions: drops, draws, and loot, and the odds, wagers, and stakes that make risk meaningful. In David Norman's Game Mechanic Mixer this family covers rules 151–200: *Drops and draws* (151–175) and *Odds and stakes* (176–200). Family sheet: [guide/04.png](https://davidnorman.dev/game-mixer/guide/04.png) (linked, not copied; see [source material](source-material.md)).

## Drops and draws

### Loot Table

A weighted list of possible rewards rolled when an enemy, chest, or event produces loot.

- **Say this to an AI:** "Define loot tables per boss with weighted entries, guaranteed drops, and independent rolls for rare items."
- **Apply:** Use to control reward variety and rarity.
- **Check:** Drop frequencies over many rolls match the weights, guaranteed drops always appear, and invalid entries are rejected.
- **Distinguish:** A Loot Table defines what can drop; [Targeted Drops](chance-and-risk.md#targeted-drops) let players influence which rewards they pursue. Mixer #168, #195.

### Procedural Loot

Items assembled randomly from parts, affixes, or stats, creating many variations.

- **Say this to an AI:** "Generate weapons from random bodies, barrels, and modifiers, and scale stats with item level."
- **Apply:** Use to keep rewards fresh and support loot-driven games.
- **Check:** Generated items use compatible parts, stats stay within ranges, and seeds reproduce results.
- **Distinguish:** Procedural Loot builds items from parts; a [Loot Table](chance-and-risk.md#loot-table) picks from predefined entries. Mixer #151.

### Targeted Drops

Letting players influence which rewards they get, such as choosing a reward category or farming specific sources.

- **Say this to an AI:** "Let players pick a reward track before opening a chest, and restrict drops to that category."
- **Apply:** Use to reduce frustration from unwanted random rewards.
- **Check:** Chosen categories constrain drops as designed, and players can change choices at the intended times.
- **Distinguish:** Targeted Drops steer rewards; [Reroll](chance-and-risk.md#reroll) replaces an offered result. Mixer #153, #157.

### Duplicate Protection

Rules that prevent or compensate repeated rewards the player already owns.

- **Say this to an AI:** "Prevent duplicate legendary cards from packs until the player owns all legendaries, then allow duplicates."
- **Apply:** Use in collection games to keep rewards meaningful.
- **Check:** Duplicates are excluded while unowned items remain, and duplicates are handled as designed afterward.
- **Distinguish:** Duplicate Protection avoids repeats; [Pity Timer](chance-and-risk.md#pity-timer) guarantees rarity after bad luck. Mixer #154.

### Pseudo-Random Distribution

Randomness shaped to feel fairer, such as drawing from shuffled bags or raising odds after misses.

- **Say this to an AI:** "Use a shuffled bag of piece types so each type appears evenly, and avoid long streaks of the same piece."
- **Apply:** Use when pure randomness feels unfair or streaky.
- **Check:** Long-run frequencies match expectations, streaks are limited as designed, and the method is not exploitable.
- **Distinguish:** Pseudo-Random Distribution smooths randomness; [Pity Timer](chance-and-risk.md#pity-timer) guarantees an outcome after a threshold. Mixer #161, #162, #163, #164.

### Pity Timer

A guarantee that a rare outcome arrives after a number of unsuccessful attempts.

- **Say this to an AI:** "Guarantee a top-rarity pull within 90 attempts, and reset the counter when one is obtained."
- **Apply:** Use to cap bad luck in reward systems.
- **Check:** The guarantee triggers at the threshold, counters reset correctly, and odds before the threshold follow the design.
- **Distinguish:** A Pity Timer guarantees after failures; [Pseudo-Random Distribution](chance-and-risk.md#pseudo-random-distribution) adjusts odds gradually. See [Pity timer](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/fun-motivation.md#pity-timer) in game-vocab-skills. Mixer #161.

### Reroll

Replacing a random offer, hand, or result with a new one, often at a cost.

- **Say this to an AI:** "Let players reroll the shop for gold, increasing the cost with each reroll in the same round."
- **Apply:** Use to give players agency over randomness.
- **Check:** Rerolls replace the intended options, costs apply and escalate as designed, and locked options stay.
- **Distinguish:** A Reroll replaces a result; [Targeted Drops](chance-and-risk.md#targeted-drops) steer what can appear. Mixer #155, #165, #166, #167.

### Rubber Banding

Adjusting difficulty, speed, or rewards based on performance or position to keep participants close.

- **Say this to an AI:** "Give trailing racers better item odds and slightly higher top speed, and reduce assistance for the leader."
- **Apply:** Use in party and racing games to keep competition close.
- **Check:** Assistance scales with position as designed, and skilled play still matters.
- **Distinguish:** Rubber Banding adjusts by standing; [Catch-Up Mechanics](resource-management.md#catch-up-mechanics) give trailing players resources. Mixer #158.

### Gacha and Loot Boxes

Paid or earned randomized rewards drawn from a pool, often with rarity tiers.

- **Say this to an AI:** "Implement a loot box that rolls rarity first, then an item within that rarity, and display the odds."
- **Apply:** Use carefully, respecting disclosure rules and regional regulations.
- **Check:** Odds match disclosures, pity and duplicate rules apply, and purchases are logged.
- **Distinguish:** Gacha and Loot Boxes are randomized reward purchases; a [Loot Table](chance-and-risk.md#loot-table) is the underlying reward list. Mixer #159, #160.

### Rare Variants

Uncommon versions of items or creatures with different stats, colors, or abilities.

- **Say this to an AI:** "Give each creature a 1 percent chance to spawn as a rare variant with alternate colors and a stat bonus."
- **Apply:** Use to create collection goals and excitement.
- **Check:** Variant rates match design, variants are visually distinct, and modifiers can change odds.
- **Distinguish:** Rare Variants are alternate versions; [Procedural Loot](chance-and-risk.md#procedural-loot) generates combinations. Mixer #169, #170, #171.

## Odds and stakes

### Push Your Luck

Choosing whether to risk accumulated rewards for more, knowing failure can lose them.

- **Say this to an AI:** "Let players keep drawing cards for points, but lose the round's points if they draw a duplicate."
- **Apply:** Use to create tension between greed and safety.
- **Check:** Banking secures rewards, busting loses the unbanked amount, and odds of busting are as designed.
- **Distinguish:** Push Your Luck risks gains by continuing; [Checkpoint Sacrifice](time-and-action-structure.md#checkpoint-sacrifice) trades away safety for reward. Mixer #176, #179, #194.

### Risk vs Reward

The trade-off where greater danger or cost offers greater payoff.

- **Say this to an AI:** "Make the optional hard route drop better loot, and show the danger clearly before players commit."
- **Apply:** Use to create meaningful decisions.
- **Check:** Higher risk options give higher expected rewards, and risks are communicated.
- **Distinguish:** Risk vs Reward is the general trade-off; [Push Your Luck](chance-and-risk.md#push-your-luck) is a repeated decision to continue risking. See [Risk vs reward](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/fun-motivation.md#risk-vs-reward) in game-vocab-skills. Mixer #188, #205.

### Advantage and Disadvantage

Rolling twice and taking the better or worse result when circumstances favor or hinder an action.

- **Say this to an AI:** "Roll two d20s with advantage and keep the higher, or with disadvantage and keep the lower; cancel them if both apply."
- **Apply:** Use to model situational modifiers simply.
- **Check:** The correct die is kept, and advantage and disadvantage cancel as designed.
- **Distinguish:** Advantage and Disadvantage modify a roll by repetition; [Skill Check](action-resolution.md#skill-check) is the roll itself. Mixer #180.

### Betting and Wagering

Staking resources on outcomes, including raising, folding, and doubling stakes.

- **Say this to an AI:** "Add betting rounds where players can check, raise, or fold, and award the pot to the winner or last remaining player."
- **Apply:** Use to add bluffing and risk assessment.
- **Check:** Bets are deducted, pots are awarded correctly, and folding removes players from the hand.
- **Distinguish:** Betting and Wagering stakes resources on outcomes; [Bluffing](information-and-hidden-state.md#bluffing) misleads opponents about hidden information. Mixer #181, #185.

### Dice Pool

Rolling multiple dice and counting successes or combining results.

- **Say this to an AI:** "Roll a number of d6s equal to the skill, count 5s and 6s as successes, and treat two sixes as a critical."
- **Apply:** Use in tabletop-style systems for granular odds.
- **Check:** Pool size reflects modifiers, successes are counted correctly, and critical rules apply.
- **Distinguish:** A Dice Pool counts results across dice; [Advantage and Disadvantage](chance-and-risk.md#advantage-and-disadvantage) keeps one of two rolls. Mixer #182, #183.

### Encounter Rate

The chance of triggering an encounter, often depending on terrain, time, or movement.

- **Say this to an AI:** "Roll for random encounters each step, with higher rates in tall grass and lower rates on roads."
- **Apply:** Use in RPGs to pace combat.
- **Check:** Encounter frequencies match rates per terrain, and modifiers apply.
- **Distinguish:** Encounter Rate sets how often encounters happen; [Loot Table](chance-and-risk.md#loot-table) sets what rewards appear. Mixer #186.

### Procedural Generation

Creating levels, worlds, or content algorithmically from rules and seeds.

- **Say this to an AI:** "Generate levels from a seed, guarantee a path from start to exit, and validate each generated level."
- **Apply:** Use for replayability and large content variety.
- **Check:** The same seed reproduces the same content, generated content is solvable, and constraints hold.
- **Distinguish:** Procedural Generation creates content; [Procedural Loot](chance-and-risk.md#procedural-loot) creates items. Mixer #193.

### Deckbuilding

Building and improving a personal deck of cards during play, drawing from it to take actions.

- **Say this to an AI:** "Start each player with a basic deck, let them add cards from rewards, remove weak cards, and shuffle the discard pile when the draw pile is empty."
- **Apply:** Use to make deck composition the core progression.
- **Check:** Draws, discards, and reshuffles follow the rules, and deck changes persist as designed.
- **Distinguish:** Deckbuilding changes the deck over play; [Drafting](interaction-and-exchange.md#drafting) selects cards from shared offers. Mixer #215, #254.

### Modifier Deck

A deck of modifiers drawn to adjust outcomes instead of dice.

- **Say this to an AI:** "Replace damage rolls with draws from an attack modifier deck containing bonuses, penalties, misses, and criticals."
- **Apply:** Use to control variance and allow deck modification as progression.
- **Check:** Draws follow deck contents, discards reshuffle when required, and deck changes apply.
- **Distinguish:** A Modifier Deck randomizes outcomes with cards; [Dice Pool](chance-and-risk.md#dice-pool) uses dice. Mixer #191.

### Proc

A chance for an extra effect to trigger when an event happens, such as a spell on hit.

- **Say this to an AI:** "Give the weapon a 15 percent chance on hit to trigger lightning, and prevent procs from triggering other procs unless designed."
- **Apply:** Use to add surprise and synergy to combat and items.
- **Check:** Proc chances match design, cooldowns or limits prevent runaway chains, and triggers are visible.
- **Distinguish:** A Proc is a triggered chance effect; [Critical Hit](action-resolution.md#critical-hit) is a chance for extra damage. Mixer #173, #174.

### Random Events and Disasters

Unpredictable events, such as fires, storms, or accidents, that disrupt plans.

- **Say this to an AI:** "Schedule random disaster checks each season, with higher fire risk for neglected buildings."
- **Apply:** Use to challenge planning in simulations.
- **Check:** Event probabilities follow conditions, effects apply, and players have ways to mitigate.
- **Distinguish:** Random Events and Disasters disrupt the game state; [Encounter Rate](chance-and-risk.md#encounter-rate) triggers combat encounters. Mixer #184, #200.
