# Time and Action Structure

How a game divides time and decides when actions happen: rewinding and looping time, clocks and deadlines, and the turn, activation, and timing rules that sequence play. In David Norman's Game Mechanic Mixer this family covers rules 001–050: *Rewinds and clocks* (001–025) and *Turns and timing* (026–050). Family sheet: [guide/01.png](https://davidnorman.dev/game-mixer/guide/01.png) (linked, not copied; see [source material](source-material.md)).

## Rewinds and clocks

### Selective Rewind

Turning back time for part of the game state while other parts are deliberately exempt, so some objects, items, or knowledge carry across the rewind.

- **Say this to an AI:** "Implement selective rewind: rewind the player and enemies, but keep collected keys and opened doors in their post-rewind state, and list every state variable as rewound or preserved."
- **Apply:** Use when a rewind should create puzzles rather than just undo mistakes, because the player can move something, rewind, and keep the result.
- **Check:** After a rewind, every variable marked preserved keeps its later value, every rewound variable returns to its earlier value, and no preserved item can be duplicated by repeating the loop.
- **Distinguish:** Selective Rewind chooses which state survives a rewind; [Limited Rewind](time-and-action-structure.md#limited-rewind) limits how far or how often time can be turned back.
- **Related examples:** [Mixer #001](https://davidnorman.dev/game-mixer/cards/001.png), [Mixer #004](https://davidnorman.dev/game-mixer/cards/004.png).

### Limited Rewind

A rewind that is capped by a resource, a time window, or a use count, so going back is a tactical choice rather than a free undo.

- **Say this to an AI:** "Add a rewind that goes back at most five seconds, costs one charge from a meter that refills slowly, and can be used after death."
- **Apply:** Use to soften harsh failure without removing tension, since the player must decide when a rewind is worth spending.
- **Check:** The rewind never exceeds its window, charges are consumed and refill as specified, and running out of charges leaves failure in place.
- **Distinguish:** Limited Rewind spends a budget to reverse recent time; [Undo and Redo](time-and-action-structure.md#undo-and-redo) steps backward and forward through recorded moves, usually in turn-based puzzles.
- **Related examples:** [Mixer #002](https://davidnorman.dev/game-mixer/cards/002.png).

### Undo and Redo

Letting the player step back through previous moves and forward again, typically in puzzles where planning and experimentation matter more than execution.

- **Say this to an AI:** "Record each move in a history stack so the player can undo to any earlier state and redo forward until a new move branches the history."
- **Apply:** Use in puzzle games to encourage experimentation, and decide whether undo is unlimited, counted, or penalized.
- **Check:** Undoing and redoing returns the exact earlier state, including counters and random outcomes, and a new move after undoing clears the redo history.
- **Distinguish:** Undo and Redo navigates a recorded move history; [Selective Rewind](time-and-action-structure.md#selective-rewind) reverses time as a fiction with rules about what persists.
- **Related examples:** [Mixer #003](https://davidnorman.dev/game-mixer/cards/003.png).

### Time Loop

A repeating span of time that resets the world to a starting state, where the player's knowledge, and sometimes specific items or abilities, carry over between loops.

- **Say this to an AI:** "Build a 20-minute time loop: at the end, reset the world, NPCs, and inventory, but keep journal entries and learned codes, and make progress depend on that knowledge."
- **Apply:** Use for mystery and exploration games where learning the schedule of events is the real progression.
- **Check:** Each loop starts from the same world state, persistent knowledge survives, and at least one route is only solvable with information from an earlier loop.
- **Distinguish:** A Time Loop resets a whole span on a schedule; [Branching Timelines](time-and-action-structure.md#branching-timelines) keeps earlier states alive as separate histories.
- **Related examples:** [Mixer #006](https://davidnorman.dev/game-mixer/cards/006.png), [Mixer #015](https://davidnorman.dev/game-mixer/cards/015.png).

### Branching Timelines

Play that splits into parallel histories, so actions in one timeline can coexist with, or affect, another timeline.

- **Say this to an AI:** "When the player rewinds and acts differently, create a new timeline branch, show the branches on a timeline view, and define which effects can cross between branches."
- **Apply:** Use when the design wants players to manage several versions of events at once, such as fighting copies of themselves or borrowing from another branch.
- **Check:** Each branch keeps its own consistent state, the branch view matches the recorded history, and cross-branch effects follow the stated rules.
- **Distinguish:** Branching Timelines keep multiple histories in play; a [Time Loop](time-and-action-structure.md#time-loop) discards the previous span except for what is designed to persist.
- **Related examples:** [Mixer #013](https://davidnorman.dev/game-mixer/cards/013.png), [Mixer #014](https://davidnorman.dev/game-mixer/cards/014.png).

### Replay Interaction

Using recordings of earlier attempts as active parts of the level, such as cooperating with, rescuing, or standing on past versions of yourself.

- **Say this to an AI:** "Record the player's inputs each run and spawn a ghost that replays them exactly, so later runs can use earlier ghosts as platforms or helpers."
- **Apply:** Use in puzzle platformers and time-travel designs where coordination across attempts is the core idea.
- **Check:** Replays reproduce the recorded run deterministically, interact with the live player as designed, and stay in sync after restarts.
- **Distinguish:** Replay Interaction makes past runs part of the puzzle; [Ghost Data](interaction-and-exchange.md#ghost-data) replays a performance mainly for comparison or racing.
- **Related examples:** [Mixer #008](https://davidnorman.dev/game-mixer/cards/008.png), [Mixer #009](https://davidnorman.dev/game-mixer/cards/009.png), [Mixer #010](https://davidnorman.dev/game-mixer/cards/010.png), [Mixer #011](https://davidnorman.dev/game-mixer/cards/011.png), [Mixer #012](https://davidnorman.dev/game-mixer/cards/012.png), [Mixer #051](https://davidnorman.dev/game-mixer/cards/051.png).

### Player-Controlled Time Flow

Time that advances, stops, or changes speed based on what the player does, such as moving, blinking, or waiting.

- **Say this to an AI:** "Advance the world clock only while the player is moving, and freeze every enemy and hazard while the player stands still."
- **Apply:** Use to turn timing into a deliberate planning tool, giving players room to read a situation before committing.
- **Check:** The world clock changes only under the stated conditions, and no hazard advances while time is meant to be stopped.
- **Distinguish:** Player-Controlled Time Flow ties the clock to player behavior; [Real-Time with Pause](time-and-action-structure.md#real-time-with-pause) lets the player halt a continuously running simulation to issue orders.
- **Related examples:** [Mixer #005](https://davidnorman.dev/game-mixer/cards/005.png), [Mixer #007](https://davidnorman.dev/game-mixer/cards/007.png), [Mixer #019](https://davidnorman.dev/game-mixer/cards/019.png).

### Checkpoint

A saved point the player returns to after failure, defining how much progress a mistake costs.

- **Say this to an AI:** "Place checkpoints so a death costs no more than about a minute of play, and restore health, enemies, and inventory to their checkpoint state on respawn."
- **Apply:** Use to tune difficulty through failure cost, and decide what state a checkpoint stores.
- **Check:** Respawning restores exactly the checkpoint state, and the distance between checkpoints matches the intended failure cost.
- **Distinguish:** A Checkpoint is a return point after failure; a save point is written by the player or system for later sessions. For save data compatibility across updates, see [Save-data versioning / migration](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/production-quality.md#save-data-versioning--migration) in game-vocab-skills.
- **Related examples:** [Mixer #016](https://davidnorman.dev/game-mixer/cards/016.png), [Mixer #277](https://davidnorman.dev/game-mixer/cards/277.png).

### Checkpoint Sacrifice

Letting the player give up, sell, or skip a checkpoint or safety net in exchange for a reward.

- **Say this to an AI:** "Let the player destroy a checkpoint for bonus gold, so dying afterward sends them back to the previous checkpoint."
- **Apply:** Use to add a voluntary risk decision to games with forgiving failure, rewarding confident players.
- **Check:** Sacrificing a checkpoint grants the reward once, and the next failure returns the player to the earlier checkpoint.
- **Distinguish:** Checkpoint Sacrifice trades away a safety net for gain; [Push Your Luck](chance-and-risk.md#push-your-luck) risks accumulated rewards by continuing.
- **Related examples:** [Mixer #016](https://davidnorman.dev/game-mixer/cards/016.png), [Mixer #017](https://davidnorman.dev/game-mixer/cards/017.png).

### Game Clock

A timer that limits a match, level, or attempt, so running out of time decides or ends play.

- **Say this to an AI:** "Add a three-minute match clock, end the match when it reaches zero, and award the win to whoever leads on score."
- **Apply:** Use to bound session length and create urgency, especially in competitive modes.
- **Check:** The clock counts at the intended rate, pauses when the game pauses, and triggers the correct result at zero, including ties.
- **Distinguish:** A Game Clock limits the whole match or attempt; a [Target Window](time-and-action-structure.md#target-window) limits how long one opportunity stays open.
- **Related examples:** [Mixer #024](https://davidnorman.dev/game-mixer/cards/024.png).

### Contested Overtime

Extra time added when a timed objective is still being contested at the deadline, ending when the contest is resolved.

- **Say this to an AI:** "If the clock hits zero while attackers are on the objective, start overtime and end it only when the objective is captured or attackers leave it for three seconds."
- **Apply:** Use in objective modes so a match is not decided by a timer while a decisive fight is still happening.
- **Check:** Overtime starts only under the contest condition, extends while the contest continues, and ends promptly once it is resolved.
- **Distinguish:** Contested Overtime extends play while a contest is unresolved; a [Game Clock](time-and-action-structure.md#game-clock) is the base limit that triggers it.
- **Related examples:** [Mixer #025](https://davidnorman.dev/game-mixer/cards/025.png).

### Escalating Quota

A required target, such as a delivery or collection goal, that rises over successive rounds or deadlines.

- **Say this to an AI:** "Set a quota due every three days, raise it by 20 percent each cycle, and end the run if the crew misses it."
- **Apply:** Use to create rising pressure in extraction, survival, and management games.
- **Check:** Each deadline checks the quota, the quota increases on schedule, and missing it triggers the stated consequence.
- **Distinguish:** An Escalating Quota is a rising requirement the player must meet; [Escalating Costs](resource-management.md#escalating-costs) raise the price of repeated purchases.
- **Related examples:** [Mixer #023](https://davidnorman.dev/game-mixer/cards/023.png).

### Scheduled Events

Events tied to real-world or in-game calendars, such as daily visitors, weekday appearances, or time-of-day availability.

- **Say this to an AI:** "Make the rare merchant appear only on in-game Sundays, and show the schedule on the calendar so players can plan for it."
- **Apply:** Use to give players reasons to return and to make the calendar part of planning.
- **Check:** Events occur only at their scheduled times, the schedule is discoverable, and clock changes or time-zone shifts are handled as intended.
- **Distinguish:** Scheduled Events depend on a calendar or clock; [Vulnerability Window](time-and-action-structure.md#vulnerability-window) is a scheduled period when something can be attacked.
- **Related examples:** [Mixer #018](https://davidnorman.dev/game-mixer/cards/018.png), [Mixer #021](https://davidnorman.dev/game-mixer/cards/021.png).

### Vulnerability Window

A scheduled period during which a normally protected base, structure, or player can be attacked.

- **Say this to an AI:** "Let each station set a weekly four-hour vulnerability window, show it publicly, and block attacks outside that window."
- **Apply:** Use in persistent multiplayer games to protect players while offline without removing conflict.
- **Check:** Attacks succeed only inside the window, window changes follow the notice rules, and the schedule is visible to attackers.
- **Distinguish:** A Vulnerability Window schedules when a target can be attacked; [Scheduled Events](time-and-action-structure.md#scheduled-events) schedule appearances or availability more generally.
- **Related examples:** [Mixer #022](https://davidnorman.dev/game-mixer/cards/022.png).

## Turns and timing

### Turn-Based Play

Play divided into turns, where each participant acts in sequence and the game waits for decisions.

- **Say this to an AI:** "Make combat turn-based: each unit acts once per round, the game waits for input, and the round ends after every unit has acted."
- **Apply:** Use when deliberate planning matters more than reflexes, and define who acts when and how often.
- **Check:** No unit acts outside its turn, the round advances only after all eligible units act, and the game state stays stable while waiting.
- **Distinguish:** Turn-Based Play waits for decisions in sequence; [Real-Time with Pause](time-and-action-structure.md#real-time-with-pause) runs continuously but can be paused.
- **Related examples:** [Mixer #029](https://davidnorman.dev/game-mixer/cards/029.png), [Mixer #031](https://davidnorman.dev/game-mixer/cards/031.png).

### Real-Time with Pause

A continuously running simulation that the player can pause to assess the situation and queue orders.

- **Say this to an AI:** "Run the battle in real time, let the player pause at any moment, and allow orders to be issued and queued while paused."
- **Apply:** Use for tactics and party games that want real-time flow with room for planning.
- **Check:** Pausing stops all simulation, including timers and cooldowns, and queued orders execute in order after unpausing.
- **Distinguish:** Real-Time with Pause halts continuous time for orders; [Turn-Based Play](time-and-action-structure.md#turn-based-play) divides time into discrete turns.
- **Related examples:** [Mixer #020](https://davidnorman.dev/game-mixer/cards/020.png).

### Action Points

A budget of points per turn that actions draw from, letting players mix cheaper and costlier actions.

- **Say this to an AI:** "Give each unit 6 action points per turn, make moving cost 1 per tile and attacking cost 3, and end the turn when points run out or the player ends it."
- **Apply:** Use when turns should allow flexible combinations of actions rather than one fixed action.
- **Check:** Actions deduct their costs, unaffordable actions are blocked, and points reset at the start of the next turn.
- **Distinguish:** Action Points budget several actions within a turn; [Cooldowns](time-and-action-structure.md#cooldown) limit how often one ability can be used over time.
- **Related examples:** [Mixer #028](https://davidnorman.dev/game-mixer/cards/028.png).

### Initiative and Turn Order

The rule that decides the sequence in which participants act, based on stats, rolls, position, or choices.

- **Say this to an AI:** "Sort turn order by each unit's speed stat, break ties randomly, and show the upcoming order in a timeline."
- **Apply:** Use whenever order affects outcomes, and decide whether order is fixed, rolled each round, or changed by actions.
- **Check:** The order follows the stated rule including tie-breaks, the displayed order matches execution, and order changes apply at the intended time.
- **Distinguish:** Initiative and Turn Order ranks who acts next; [Alternating Activation](time-and-action-structure.md#alternating-activation) decides which side activates next.
- **Related examples:** [Mixer #031](https://davidnorman.dev/game-mixer/cards/031.png), [Mixer #033](https://davidnorman.dev/game-mixer/cards/033.png).

### Alternating Activation

Sides take turns activating one unit at a time, rather than one side moving all its units before the other acts.

- **Say this to an AI:** "Alternate activations between players one unit at a time, and when one side runs out of units, let the other activate its remaining units."
- **Apply:** Use to keep both players engaged and to make outnumbering meaningful, since a smaller force acts more often early in the round.
- **Check:** Activations alternate correctly, exhausted sides are skipped, and the round ends when all units have activated.
- **Distinguish:** Alternating Activation interleaves sides unit by unit; [Initiative and Turn Order](time-and-action-structure.md#initiative-and-turn-order) orders individual units.
- **Related examples:** [Mixer #029](https://davidnorman.dev/game-mixer/cards/029.png).

### Random Activation

Determining who acts next by drawing tokens, cards, or chits, so activation order is partly unpredictable.

- **Say this to an AI:** "Put one token per unit in a bag, draw tokens to decide activations, and refill the bag at the end of the round."
- **Apply:** Use to add uncertainty and tension to turn order in tabletop-style tactics.
- **Check:** Each unit activates once per round, draws are random without replacement, and the bag resets each round.
- **Distinguish:** Random Activation draws the next actor; [Alternating Activation](time-and-action-structure.md#alternating-activation) strictly alternates sides.
- **Related examples:** [Mixer #030](https://davidnorman.dev/game-mixer/cards/030.png).

### Simultaneous Action Selection

All participants choose actions secretly, then actions are revealed and resolved together.

- **Say this to an AI:** "Have both players plan orders for the next five seconds, lock them in, then simulate both sides at once."
- **Apply:** Use to create prediction and bluffing in tactics games, since players commit without knowing the opponent's plan.
- **Check:** Choices stay hidden until all are committed, resolution handles conflicts consistently, and neither side gains information mid-planning.
- **Distinguish:** Simultaneous Action Selection commits hidden plans before resolution; [Turn-Based Play](time-and-action-structure.md#turn-based-play) lets later actors see earlier actions.
- **Related examples:** [Mixer #032](https://davidnorman.dev/game-mixer/cards/032.png), [Mixer #340](https://davidnorman.dev/game-mixer/cards/340.png).

### Interrupts and Reactions

Actions held in reserve and triggered by an opponent's move, such as firing when an enemy crosses a watched area.

- **Say this to an AI:** "Let a unit spend its remaining action points to overwatch, then automatically shoot the first enemy that moves within its view."
- **Apply:** Use to make positioning and movement risky and to reward holding actions back.
- **Check:** Reactions trigger only on their defined conditions, consume the reserved resource, and resolve before or after the triggering action as specified.
- **Distinguish:** Interrupts and Reactions respond to an opponent's action; [Counterattack](action-resolution.md#counterattack) strikes back specifically after being attacked.
- **Related examples:** [Mixer #034](https://davidnorman.dev/game-mixer/cards/034.png).

### Attack Tokens

A limited pool of permissions that enemies must hold to attack, capping how many enemies can attack at once.

- **Say this to an AI:** "Create two melee attack tokens; enemies must claim a token before attacking and release it afterward, so only two attack at a time."
- **Apply:** Use in action games with many enemies to keep fights readable and fair without weakening each enemy.
- **Check:** The number of simultaneous attackers never exceeds the token count, and tokens are released when attacks end or enemies die.
- **Distinguish:** Attack Tokens limit concurrent attackers; [Telegraphing](information-and-hidden-state.md#telegraphing) makes each attack readable.
- **Related examples:** [Mixer #035](https://davidnorman.dev/game-mixer/cards/035.png).

### Extra Turns

Bonus actions or turns granted when a condition is met, such as exploiting a weakness.

- **Say this to an AI:** "When an attack hits an enemy weakness, grant the attacker one extra action, limited to one extra action per turn."
- **Apply:** Use to reward exploiting weaknesses and to create snowballing turns that players plan around.
- **Check:** Extra actions trigger only on the condition, respect any cap, and do not chain indefinitely.
- **Distinguish:** Extra Turns reward a condition with more actions; [Action Points](time-and-action-structure.md#action-points) are the normal per-turn budget.
- **Related examples:** [Mixer #036](https://davidnorman.dev/game-mixer/cards/036.png).

### Cooldown

A waiting period after using an ability before it can be used again.

- **Say this to an AI:** "Give the dash a 4-second cooldown that starts when the dash ends, and show the remaining time on the ability icon."
- **Apply:** Use to pace powerful abilities and create decision timing in real-time games.
- **Check:** The ability cannot be used during its cooldown, the cooldown starts at the specified moment, and the UI shows the remaining time accurately.
- **Distinguish:** A Cooldown limits reuse of one ability over time; [Action Points](time-and-action-structure.md#action-points) limit total actions in a turn.
- **Related examples:** [Mixer #038](https://davidnorman.dev/game-mixer/cards/038.png).

### Target Window

A limited time during which a target or opportunity can be acted on before it disappears or the chance is lost.

- **Say this to an AI:** "Show each target for 1.5 seconds, score hits only while it is visible, and shorten the window as the level progresses."
- **Apply:** Use in shooting galleries, rhythm games, and reaction challenges to set the pace.
- **Check:** Actions outside the window do not count, and window lengths follow the difficulty curve.
- **Distinguish:** A Target Window limits one opportunity; a [Game Clock](time-and-action-structure.md#game-clock) limits the whole match or attempt.
- **Related examples:** [Mixer #040](https://davidnorman.dev/game-mixer/cards/040.png).

### Microgame

A very short challenge, often a few seconds long, that asks for one quick action and chains into the next.

- **Say this to an AI:** "Create a series of 4-second microgames, each with a one-word instruction, speeding up as the player succeeds."
- **Apply:** Use for party games and rapid variety, where instant comprehension matters.
- **Check:** Each microgame is understandable within its time, success and failure are judged correctly, and pacing ramps as designed.
- **Distinguish:** A Microgame is a tiny self-contained challenge; a [Quick-Time Event](action-resolution.md#quick-time-event) is a prompted input inside a larger scene.
- **Related examples:** [Mixer #041](https://davidnorman.dev/game-mixer/cards/041.png).

### Order Queue

A sequence of requests that arrive over time and must be fulfilled before they expire.

- **Say this to an AI:** "Spawn customer orders in a queue with patience timers, score completed orders, and penalize expired ones."
- **Apply:** Use in time-management and cooking games to create prioritization pressure.
- **Check:** Orders appear, expire, and score as specified, and the queue display matches the underlying order list.
- **Distinguish:** An Order Queue is a stream of tasks to fulfill; [Task Priorities](time-and-action-structure.md#task-priorities) decide which pending work agents do first.
- **Related examples:** [Mixer #042](https://davidnorman.dev/game-mixer/cards/042.png).

### Programmed Behavior

Units that act automatically according to prioritized condition-action rules set by the player.

- **Say this to an AI:** "Let the player write priority rules like 'if ally HP < 40%, heal' and have party members follow them automatically in battle."
- **Apply:** Use to let players automate party behavior while keeping strategic control through rule design.
- **Check:** Rules are evaluated in priority order, the first matching rule runs, and fallback behavior applies when none match.
- **Distinguish:** Programmed Behavior automates agents through player-set rules; [Instruction Programming](puzzle-and-pattern.md#instruction-programming) is a puzzle where writing commands is the solution.
- **Related examples:** [Mixer #043](https://davidnorman.dev/game-mixer/cards/043.png), [Mixer #044](https://davidnorman.dev/game-mixer/cards/044.png).

### Task Priorities

Assigning work to autonomous workers by priority, designation, or job settings.

- **Say this to an AI:** "Let the player mark tiles to dig and set each worker's job priorities, so idle workers take the highest-priority available task."
- **Apply:** Use in colony and management simulations where the player directs rather than controls units.
- **Check:** Workers pick the highest-priority reachable task, respect disabled jobs, and do not claim the same task twice.
- **Distinguish:** Task Priorities allocate work among agents; [Programmed Behavior](time-and-action-structure.md#programmed-behavior) chooses actions from condition rules.
- **Related examples:** [Mixer #045](https://davidnorman.dev/game-mixer/cards/045.png).

### Downtime Phase

A phase between missions or battles where players recover, prepare, and manage longer-term resources.

- **Say this to an AI:** "After each expedition, return to town with a downtime phase where heroes heal stress, upgrade gear, and can skip the next mission."
- **Apply:** Use to pace intense gameplay and give strategic decisions a home between action.
- **Check:** Downtime actions are limited as designed, their effects carry into the next mission, and the phase ends cleanly.
- **Distinguish:** A Downtime Phase is a between-mission management period; [Between-Round Shop](resource-management.md#between-round-shop) is specifically a purchasing step between rounds.
- **Related examples:** [Mixer #046](https://davidnorman.dev/game-mixer/cards/046.png).

### Role Selection

Players choose roles or actions each round, and the chosen role grants its effect to everyone, often with a bonus for the chooser.

- **Say this to an AI:** "Each round, players take turns picking a role; the picker gets the role's bonus, and every other player may take the base action."
- **Apply:** Use in strategy board games to create shared actions and competition over who picks first.
- **Check:** Each role is picked at most once per round, bonuses go only to the picker, and roles reset next round.
- **Distinguish:** Role Selection shares one player's choice with everyone; [Worker Placement](time-and-action-structure.md#worker-placement) claims exclusive action spaces.
- **Related examples:** [Mixer #047](https://davidnorman.dev/game-mixer/cards/047.png).

### Action Track

A shared track where positions represent time or progress, and the participant furthest behind acts next.

- **Say this to an AI:** "Place players on a time track; after each turn, the player furthest behind on the track takes the next turn, moving forward by the time cost of their action."
- **Apply:** Use to balance cheap frequent actions against expensive powerful ones.
- **Check:** The furthest-behind player always acts next, ties follow the stated rule, and action costs move pieces correctly.
- **Distinguish:** An Action Track orders turns by position; [Initiative and Turn Order](time-and-action-structure.md#initiative-and-turn-order) orders turns by stats or rolls.
- **Related examples:** [Mixer #048](https://davidnorman.dev/game-mixer/cards/048.png), [Mixer #049](https://davidnorman.dev/game-mixer/cards/049.png).

### Worker Placement

Players place limited workers on action spaces to claim actions, and occupied spaces are blocked or less rewarding.

- **Say this to an AI:** "Give each player three workers, let them place one per turn on an action space, and block spaces that already hold a worker unless the space allows sharing."
- **Apply:** Use in strategy games to create competition over actions and planning around scarcity.
- **Check:** Workers are limited, blocked spaces reject placement as designed, and workers return at the end of the round.
- **Distinguish:** Worker Placement claims action spaces with limited workers; [Role Selection](time-and-action-structure.md#role-selection) picks actions that others may also use.
- **Related examples:** [Mixer #050](https://davidnorman.dev/game-mixer/cards/050.png).
