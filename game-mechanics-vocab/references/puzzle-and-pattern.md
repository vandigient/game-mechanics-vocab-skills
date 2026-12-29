# Puzzle and Pattern

How players find, deduce, and construct solutions: following clues and recognizing patterns, and building solutions through logic, physics, programs, and matching. In David Norman's Game Mechanic Mixer this family covers rules 401–450: *Following the clues* (401–425) and *Building a solution* (426–450). Family sheet: [guide/09.png](https://davidnorman.dev/game-mixer/guide/09.png) (linked, not copied; see [source material](source-material.md)).

## Following the clues

### Deduction

Reaching conclusions by eliminating possibilities using clues and constraints.

- **Say this to an AI:** "Give players clues that eliminate suspects, and ensure exactly one solution is consistent with all clues."
- **Apply:** Use in mystery and logic games.
- **Check:** The solution is unique, clues are sufficient, and contradictions are detectable.
- **Distinguish:** Deduction eliminates possibilities; [Pattern Recognition](puzzle-and-pattern.md#pattern-recognition) identifies regularities.
- **Related examples:** [Mixer #408](https://davidnorman.dev/game-mixer/cards/408.png), [Mixer #409](https://davidnorman.dev/game-mixer/cards/409.png), [Mixer #417](https://davidnorman.dev/game-mixer/cards/417.png).

### Pattern Recognition

Identifying similarities, differences, or anomalies in visual or symbolic patterns.

- **Say this to an AI:** "Generate scenes with occasional anomalies, and ask players to spot whether the scene differs from the normal one."
- **Apply:** Use in observation puzzles.
- **Check:** Anomalies are detectable, normal scenes are consistent, and false positives are avoided.
- **Distinguish:** Pattern Recognition spots regularities or anomalies; [Deduction](puzzle-and-pattern.md#deduction) reasons from clues.
- **Related examples:** [Mixer #405](https://davidnorman.dev/game-mixer/cards/405.png), [Mixer #411](https://davidnorman.dev/game-mixer/cards/411.png), [Mixer #423](https://davidnorman.dev/game-mixer/cards/423.png).

### Lock and Key

Progress gated by obtaining a required item, ability, or condition that opens a barrier.

- **Say this to an AI:** "Lock the east door until the player finds its key, consume the key on use, and place the key before the door in progression."
- **Apply:** Use to structure exploration.
- **Check:** Locks open only with the correct key, consumed keys behave as designed, and progression cannot soft-lock.
- **Distinguish:** Lock and Key gates progress; [Sequence Breaking](space-and-position.md#sequence-breaking) bypasses intended order.
- **Related examples:** [Mixer #413](https://davidnorman.dev/game-mixer/cards/413.png), [Mixer #414](https://davidnorman.dev/game-mixer/cards/414.png).

### Escape Room Puzzle

A contained space filled with interconnected puzzles, hidden objects, and mechanisms leading to escape.

- **Say this to an AI:** "Build a room with nested mechanisms, where solving one reveals a clue or tool for the next."
- **Apply:** Use for layered puzzle experiences.
- **Check:** Puzzle dependencies are solvable in order, and hints exist for obscure steps.
- **Distinguish:** An Escape Room Puzzle chains mechanisms in a space; [Lock and Key](puzzle-and-pattern.md#lock-and-key) is one gating pattern.
- **Related examples:** [Mixer #412](https://davidnorman.dev/game-mixer/cards/412.png).

### Investigation

Gathering and connecting evidence to solve a mystery, often across locations and sources.

- **Say this to an AI:** "Let players collect evidence, compare fingerprints, and link clues on a deduction board."
- **Apply:** Use in detective games.
- **Check:** Evidence supports the solution, connections are validated, and wrong conclusions have feedback.
- **Distinguish:** Investigation gathers and connects evidence; [Deduction](puzzle-and-pattern.md#deduction) is the reasoning itself.
- **Related examples:** [Mixer #402](https://davidnorman.dev/game-mixer/cards/402.png), [Mixer #403](https://davidnorman.dev/game-mixer/cards/403.png), [Mixer #404](https://davidnorman.dev/game-mixer/cards/404.png).

### Constraint Logic Puzzle

A puzzle solved by satisfying a set of constraints, such as filling grids under rules.

- **Say this to an AI:** "Generate nonogram puzzles with unique solutions, and validate player entries against row and column clues."
- **Apply:** Use for logic puzzle games.
- **Check:** Puzzles have unique solutions, and validation matches constraints.
- **Distinguish:** A Constraint Logic Puzzle satisfies rules; [Deduction](puzzle-and-pattern.md#deduction) is broader reasoning.
- **Related examples:** [Mixer #420](https://davidnorman.dev/game-mixer/cards/420.png), [Mixer #421](https://davidnorman.dev/game-mixer/cards/421.png), [Mixer #422](https://davidnorman.dev/game-mixer/cards/422.png).

## Building a solution

### Block Pushing Puzzle

Moving blocks or objects on a grid under movement restrictions to reach a goal.

- **Say this to an AI:** "Implement grid pushing where the player can push but not pull crates, detect solved states, and support undo."
- **Apply:** Use for spatial planning puzzles.
- **Check:** Pushes follow rules, deadlocks are detectable, and win conditions trigger.
- **Distinguish:** Block Pushing Puzzle moves objects under constraints; [Physics Puzzle](puzzle-and-pattern.md#physics-puzzle) uses physical simulation.
- **Related examples:** [Mixer #436](https://davidnorman.dev/game-mixer/cards/436.png), [Mixer #437](https://davidnorman.dev/game-mixer/cards/437.png), [Mixer #438](https://davidnorman.dev/game-mixer/cards/438.png).

### Physics Puzzle

Puzzles solved using physical simulation, such as gravity, collisions, and structures.

- **Say this to an AI:** "Let players place objects that interact physically, simulate the result, and check whether the goal is reached."
- **Apply:** Use for emergent puzzle solving.
- **Check:** Simulation is stable and deterministic enough, and goals are achievable.
- **Distinguish:** Physics Puzzle relies on simulation; [Block Pushing Puzzle](puzzle-and-pattern.md#block-pushing-puzzle) uses discrete rules.
- **Related examples:** [Mixer #431](https://davidnorman.dev/game-mixer/cards/431.png), [Mixer #432](https://davidnorman.dev/game-mixer/cards/432.png), [Mixer #433](https://davidnorman.dev/game-mixer/cards/433.png), [Mixer #434](https://davidnorman.dev/game-mixer/cards/434.png), [Mixer #435](https://davidnorman.dev/game-mixer/cards/435.png).

### Instruction Programming

Solving puzzles by writing sequences of commands that control agents.

- **Say this to an AI:** "Let players write programs with move, turn, and loop commands to guide a robot to the goal."
- **Apply:** Use to teach programming concepts.
- **Check:** Programs execute as written, limits on instructions apply, and success is detected.
- **Distinguish:** Instruction Programming writes commands as the solution; [Programmed Behavior](time-and-action-structure.md#programmed-behavior) automates gameplay agents.
- **Related examples:** [Mixer #428](https://davidnorman.dev/game-mixer/cards/428.png), [Mixer #429](https://davidnorman.dev/game-mixer/cards/429.png), [Mixer #430](https://davidnorman.dev/game-mixer/cards/430.png).

### Match-Three

Swapping or selecting tiles to align matching items, clearing them and often causing cascades.

- **Say this to an AI:** "Let players swap adjacent tiles, clear matches of three or more, drop tiles to fill gaps, and resolve cascades."
- **Apply:** Use for accessible puzzle games.
- **Check:** Matches are detected correctly, cascades resolve, and boards without moves are reshuffled.
- **Distinguish:** Match-Three clears aligned matches; [Set Collection](puzzle-and-pattern.md#set-collection) gathers related items.
- **Related examples:** [Mixer #440](https://davidnorman.dev/game-mixer/cards/440.png), [Mixer #441](https://davidnorman.dev/game-mixer/cards/441.png), [Mixer #442](https://davidnorman.dev/game-mixer/cards/442.png), [Mixer #443](https://davidnorman.dev/game-mixer/cards/443.png).

### Cascade

Chain reactions where one clear causes more clears, multiplying rewards.

- **Say this to an AI:** "After clears, drop tiles and resolve new matches automatically, increasing the combo multiplier per cascade."
- **Apply:** Use to reward setups.
- **Check:** Cascades continue until no matches remain, and multipliers apply.
- **Distinguish:** A Cascade is a chain of automatic clears; [Match-Three](puzzle-and-pattern.md#match-three) is the matching rule.
- **Related examples:** [Mixer #441](https://davidnorman.dev/game-mixer/cards/441.png).

### Set Collection

Gathering groups of related items for rewards.

- **Say this to an AI:** "Reward players for completing sets of items, with bigger rewards for rarer sets."
- **Apply:** Use to motivate collection.
- **Check:** Sets are recognized when complete, rewards are granted once, and progress is shown.
- **Distinguish:** Set Collection gathers groups; [Match-Three](puzzle-and-pattern.md#match-three) clears matches.
- **Related examples:** [Mixer #448](https://davidnorman.dev/game-mixer/cards/448.png), [Mixer #449](https://davidnorman.dev/game-mixer/cards/449.png).

### Word Building

Forming words from letters or tiles, often scored by length or rarity.

- **Say this to an AI:** "Give players letter tiles, validate words against a dictionary, and score by letter values."
- **Apply:** Use in word games.
- **Check:** Words are validated, tiles are consumed correctly, and scores follow rules.
- **Distinguish:** Word Building forms words; [Pattern Recognition](puzzle-and-pattern.md#pattern-recognition) identifies patterns.
- **Related examples:** [Mixer #418](https://davidnorman.dev/game-mixer/cards/418.png), [Mixer #419](https://davidnorman.dev/game-mixer/cards/419.png), [Mixer #450](https://davidnorman.dev/game-mixer/cards/450.png).

### Tile Placement

Placing tiles or pieces to build patterns, routes, or structures under placement rules.

- **Say this to an AI:** "Let players place tiles from a hand onto a grid, matching edges, and score completed features."
- **Apply:** Use in board and puzzle games.
- **Check:** Placement rules are enforced, and scoring evaluates features correctly.
- **Distinguish:** Tile Placement builds by placing pieces; [Block Pushing Puzzle](puzzle-and-pattern.md#block-pushing-puzzle) moves existing pieces.
- **Related examples:** [Mixer #426](https://davidnorman.dev/game-mixer/cards/426.png), [Mixer #439](https://davidnorman.dev/game-mixer/cards/439.png).
