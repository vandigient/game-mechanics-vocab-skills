# Action Resolution

How player actions are performed and how their outcomes are decided: input skill and precision, and the combat, failure, and consequence rules that turn actions into results. In David Norman's Game Mechanic Mixer this family covers rules 101–150: *Inputs and precision* (101–125) and *Rules and consequences* (126–150). Family sheet: [guide/03.png](https://davidnorman.dev/game-mixer/guide/03.png) (linked, not copied; see [source material](source-material.md)).

## Inputs and precision

### Dexterity Challenge

An action whose success depends on physical precision, timing, or fine control of input.

- **Say this to an AI:** "Make each step a separate input, so balance depends on how carefully the player places each foot."
- **Apply:** Use when the fun comes from executing the action well rather than choosing it.
- **Check:** Outcomes vary with input precision, skilled players succeed more often, and difficulty comes from control rather than hidden randomness.
- **Distinguish:** A Dexterity Challenge tests execution; a [Skill Check](action-resolution.md#skill-check) resolves success from stats and chance.
- **Related examples:** [Mixer #101](https://davidnorman.dev/game-mixer/cards/101.png), [Mixer #102](https://davidnorman.dev/game-mixer/cards/102.png), [Mixer #105](https://davidnorman.dev/game-mixer/cards/105.png).

### Rhythm Action

Actions judged against musical beats or timed cues, scoring accuracy of timing.

- **Say this to an AI:** "Judge each input against the beat, grade it perfect, good, or miss within timing windows, and keep score and combo."
- **Apply:** Use in music games and rhythm-based combat.
- **Check:** Timing windows match the audio, latency calibration works, and grades follow the windows.
- **Distinguish:** Rhythm Action judges timing against music; a [Timed Hit](action-resolution.md#timed-hit) adds a timing input to another action such as an attack.
- **Related examples:** [Mixer #107](https://davidnorman.dev/game-mixer/cards/107.png), [Mixer #108](https://davidnorman.dev/game-mixer/cards/108.png), [Mixer #109](https://davidnorman.dev/game-mixer/cards/109.png).

### Quick-Time Event

A prompted input during a scripted scene that must be performed correctly, often within a short time.

- **Say this to an AI:** "During the chase cutscene, show a button prompt for one second, and branch to the failure animation if it is missed."
- **Apply:** Use to keep players engaged in cinematic moments, with care for accessibility.
- **Check:** Prompts appear at the intended moments, success and failure branch correctly, and remapping or accessibility options work.
- **Distinguish:** A Quick-Time Event is a prompted reaction in a scene; a [Microgame](time-and-action-structure.md#microgame) is a tiny standalone challenge.
- **Related examples:** [Mixer #121](https://davidnorman.dev/game-mixer/cards/121.png).

### Timed Hit

A well-timed input during an attack, block, or action that improves its result.

- **Say this to an AI:** "Let the player press the button on impact to boost damage by 50 percent, with a timing window of 100 milliseconds."
- **Apply:** Use to add execution skill to turn-based or menu-driven actions.
- **Check:** The bonus applies only within the window, and feedback shows whether the timing succeeded.
- **Distinguish:** A Timed Hit boosts an action through timing; [Rhythm Action](action-resolution.md#rhythm-action) scores timing against music.
- **Related examples:** [Mixer #122](https://davidnorman.dev/game-mixer/cards/122.png), [Mixer #123](https://davidnorman.dev/game-mixer/cards/123.png).

### Aim and Recoil Control

Aiming accuracy affected by recoil patterns, spread, and the player's compensation.

- **Say this to an AI:** "Give each weapon a recoil pattern that climbs during sustained fire, and let players compensate by pulling aim down."
- **Apply:** Use in shooters to make weapon handling a skill.
- **Check:** Recoil follows the pattern, compensation offsets it, and spread resets after firing stops.
- **Distinguish:** Aim and Recoil Control concerns accuracy under recoil; [Lock-On Targeting](action-resolution.md#lock-on-targeting) selects targets automatically or semi-automatically.
- **Related examples:** [Mixer #114](https://davidnorman.dev/game-mixer/cards/114.png).

### Lock-On Targeting

Selecting one or more targets so attacks home in or stay focused on them.

- **Say this to an AI:** "Let the player paint multiple enemies with lock-on, then fire homing shots at all locked targets."
- **Apply:** Use to reduce aiming burden or enable multi-target attacks.
- **Check:** Locks apply only to valid targets, homing shots track locked targets, and locks clear when targets die or leave range.
- **Distinguish:** Lock-On Targeting selects targets; [Aim and Recoil Control](action-resolution.md#aim-and-recoil-control) is manual accuracy.
- **Related examples:** [Mixer #113](https://davidnorman.dev/game-mixer/cards/113.png).

### Gesture and Drawn Input

Drawing shapes, tracing paths, or performing gestures as the input that creates objects or casts actions.

- **Say this to an AI:** "Let the player draw lines that become solid physics objects, and recognize rune shapes to cast spells."
- **Apply:** Use on touch, mouse, or motion controls to make input expressive.
- **Check:** Drawn objects behave physically as intended, and gesture recognition tolerates reasonable variation.
- **Distinguish:** Gesture and Drawn Input uses shapes as commands; [Dexterity Challenge](action-resolution.md#dexterity-challenge) tests precision of execution.
- **Related examples:** [Mixer #116](https://davidnorman.dev/game-mixer/cards/116.png), [Mixer #117](https://davidnorman.dev/game-mixer/cards/117.png).

### Combo System

Chaining attacks or actions in sequence for greater effect, often with timing and cancel rules.

- **Say this to an AI:** "Define combo chains where attacks link if the next input arrives during the recovery window, and scale damage down for longer combos."
- **Apply:** Use in action games to reward execution and create expressive combat.
- **Check:** Combos link only within windows, damage scaling applies, and the combo counter resets when the chain breaks.
- **Distinguish:** A Combo System chains player actions; [Juggling](action-resolution.md#juggling) keeps an opponent airborne to extend a combo. For cancelling animations into other actions, see game-vocab-skills.
- **Related examples:** [Mixer #142](https://davidnorman.dev/game-mixer/cards/142.png).

### Quick Reflex Input

Forgiving or demanding input timing around hazards and jumps, where small timing margins decide success.

- **Say this to an AI:** "Tune jump timing margins and check whether players miss jumps because of strict timing rather than level design."
- **Apply:** Use when reviewing platforming responsiveness.
- **Check:** Timing margins match the intended difficulty, and input forgiveness behaves consistently across frame rates.
- **Distinguish:** Quick Reflex Input is about timing margins; for the specific forgiveness techniques, see [Coyote time](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/game-feel.md#coyote-time) and [Input buffering](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/game-feel.md#input-buffering) in game-vocab-skills.
- **Related examples:** [Mixer #103](https://davidnorman.dev/game-mixer/cards/103.png), [Mixer #124](https://davidnorman.dev/game-mixer/cards/124.png).

## Rules and consequences

### Skill Check

Resolving an action by comparing a stat plus randomness against a difficulty, common in tabletop-style systems.

- **Say this to an AI:** "Resolve lockpicking with a d20 plus skill against difficulty 15, and show the roll and modifiers."
- **Apply:** Use when outcomes should reflect character ability and chance.
- **Check:** Modifiers apply correctly, success thresholds match difficulty, and results are shown clearly.
- **Distinguish:** A Skill Check resolves by stats and chance; a [Dexterity Challenge](action-resolution.md#dexterity-challenge) resolves by player execution.
- **Related examples:** [Mixer #137](https://davidnorman.dev/game-mixer/cards/137.png), [Mixer #138](https://davidnorman.dev/game-mixer/cards/138.png).

### Degrees of Success

Outcomes graded beyond pass or fail, such as critical success, partial success, or failure with a complication.

- **Say this to an AI:** "Grade each check as critical success, success, partial success with a cost, or failure, and define the consequence for each grade."
- **Apply:** Use to make outcomes nuanced and keep stories moving.
- **Check:** Each grade triggers its defined consequence, and thresholds between grades are consistent.
- **Distinguish:** Degrees of Success grades outcomes; [Fail Forward](action-resolution.md#fail-forward) ensures failure still changes the situation.
- **Related examples:** [Mixer #137](https://davidnorman.dev/game-mixer/cards/137.png).

### Fail Forward

Failure that still advances play, usually with a cost or complication, instead of stopping progress.

- **Say this to an AI:** "When a dialogue check fails, continue the scene but add a complication rather than blocking the path."
- **Apply:** Use in narrative and investigation games to avoid dead ends.
- **Check:** Failed checks lead to new situations or costs, and no required path becomes impossible.
- **Distinguish:** Fail Forward keeps play moving after failure; [Degrees of Success](action-resolution.md#degrees-of-success) defines outcome grades.
- **Related examples:** [Mixer #138](https://davidnorman.dev/game-mixer/cards/138.png).

### Auto-Battler

Combat that resolves automatically from earlier preparation, such as unit placement and composition.

- **Say this to an AI:** "After the planning phase, simulate combat automatically based on unit positions, stats, and targeting rules."
- **Apply:** Use when strategy lies in preparation rather than execution.
- **Check:** Simulations follow deterministic rules given the same seed, and outcomes reflect preparation choices.
- **Distinguish:** An Auto-Battler resolves combat without direct control; [Programmed Behavior](time-and-action-structure.md#programmed-behavior) lets players set rules that units follow.
- **Related examples:** [Mixer #131](https://davidnorman.dev/game-mixer/cards/131.png).

### Combat Stamina

A resource spent by attacking, blocking, and dodging, limiting how long a fighter can keep acting.

- **Say this to an AI:** "Spend stamina on attacks, rolls, and blocks, regenerate it when idle, and prevent actions when stamina is insufficient."
- **Apply:** Use to pace combat and punish overcommitting.
- **Check:** Actions consume stamina, regeneration follows the rules, and exhausted characters cannot perform costly actions.
- **Distinguish:** Combat Stamina limits actions in fights; [Stamina](resource-management.md#stamina) covers exertion limits more generally.
- **Related examples:** [Mixer #133](https://davidnorman.dev/game-mixer/cards/133.png).

### Critical Hit

A chance for an attack to deal extra damage or effect, often based on stats.

- **Say this to an AI:** "Give each attack a critical chance based on speed, and double damage on a critical hit."
- **Apply:** Use to add spikes of excitement and variance to combat.
- **Check:** Critical chance matches the formula, multipliers apply correctly, and feedback marks critical hits.
- **Distinguish:** A Critical Hit is a chance-based bonus on an attack; [Proc](chance-and-risk.md#proc) is a chance for an extra effect to trigger.
- **Related examples:** [Mixer #135](https://davidnorman.dev/game-mixer/cards/135.png).

### Counterattack

Striking back automatically or conditionally after being attacked.

- **Say this to an AI:** "When a unit is attacked from within its own range, let it counterattack once."
- **Apply:** Use in tactics games to make range and positioning matter.
- **Check:** Counters trigger only under the rules, happen at most the allowed times, and respect range.
- **Distinguish:** A Counterattack responds to being attacked; [Interrupts and Reactions](time-and-action-structure.md#interrupts-and-reactions) respond to any triggering action.
- **Related examples:** [Mixer #134](https://davidnorman.dev/game-mixer/cards/134.png).

### Guarding and Mix-ups

Defensive stances that block certain attacks, and offensive choices that beat specific defenses.

- **Say this to an AI:** "Block high attacks with standing guard and low attacks with crouching guard, and give attackers overheads and lows that beat one guard."
- **Apply:** Use in fighting games to create reads and mind games.
- **Check:** Guards block only the attacks they cover, and mix-up attacks beat the intended guards.
- **Distinguish:** Guarding and Mix-ups are a defense-versus-offense guessing game; [Parry and Dodge Windows](action-resolution.md#parry-and-dodge-windows) reward timed defense.
- **Related examples:** [Mixer #140](https://davidnorman.dev/game-mixer/cards/140.png), [Mixer #150](https://davidnorman.dev/game-mixer/cards/150.png).

### Parry and Dodge Windows

Timed defensive actions that negate or punish attacks when performed within a short window.

- **Say this to an AI:** "Allow a parry within 8 frames before impact that staggers the attacker, and a dodge with invulnerable frames."
- **Apply:** Use to reward reading and timing in action combat.
- **Check:** Windows match the frame data, successful defenses trigger their rewards, and mistimed defenses fail.
- **Distinguish:** Parry and Dodge Windows are timed defenses; [Guarding and Mix-ups](action-resolution.md#guarding-and-mix-ups) are held defenses beaten by attack types.
- **Related examples:** [Mixer #145](https://davidnorman.dev/game-mixer/cards/145.png).

### Hit Location

Damage and effects that depend on where a target is hit, such as head, limbs, or weak points.

- **Say this to an AI:** "Apply headshot multipliers, disable limbs when they take enough damage, and show hit location feedback."
- **Apply:** Use to reward accuracy and create tactical targeting.
- **Check:** Hit detection identifies locations correctly, and location effects apply as designed.
- **Distinguish:** Hit Location depends on where a hit lands; [Part Detachment](action-resolution.md#part-detachment) removes components from a target.
- **Related examples:** [Mixer #141](https://davidnorman.dev/game-mixer/cards/141.png).

### Part Detachment

Components of a vehicle, machine, or creature that can be damaged and removed, changing its capabilities.

- **Say this to an AI:** "Let weapons and wheels be shot off vehicles, and reduce speed or firepower when parts are lost."
- **Apply:** Use in vehicle combat and boss fights to make targeting strategic.
- **Check:** Parts detach at their damage thresholds, stats change accordingly, and detached parts behave physically.
- **Distinguish:** Part Detachment removes components; [Hit Location](action-resolution.md#hit-location) modifies effects by where hits land.
- **Related examples:** [Mixer #146](https://davidnorman.dev/game-mixer/cards/146.png).

### Juggling

Keeping an opponent airborne with follow-up hits to extend a combo.

- **Say this to an AI:** "Launch enemies into the air and allow aerial follow-ups, reducing launch height with each hit to limit combo length."
- **Apply:** Use in action and fighting games for stylish combos.
- **Check:** Launched enemies stay airborne during follow-ups, and anti-infinite scaling limits combo length.
- **Distinguish:** Juggling extends combos on airborne targets; a [Combo System](action-resolution.md#combo-system) links actions generally.
- **Related examples:** [Mixer #142](https://davidnorman.dev/game-mixer/cards/142.png).

### Friendly Fire

Damage or harm that can affect allies, adding risk to positioning and area attacks.

- **Say this to an AI:** "Enable friendly fire for explosives only, and show a warning when an ally is in the blast radius."
- **Apply:** Use to add caution and teamwork in tactical games.
- **Check:** Friendly damage applies only where enabled, and team damage is attributed correctly.
- **Distinguish:** Friendly Fire harms allies; [Area Control](space-and-position.md#area-control) concerns holding space.
- **Related examples:** [Mixer #139](https://davidnorman.dev/game-mixer/cards/139.png).

### Morale and Rout

A morale state that drops under pressure and can cause units to panic, flee, or disobey.

- **Say this to an AI:** "Track morale per unit, lower it when allies die or under fire, and make units flee when morale breaks."
- **Apply:** Use in tactics and war games to model fear and cohesion.
- **Check:** Morale changes follow events, broken units behave as designed, and recovery conditions work.
- **Distinguish:** Morale and Rout models willingness to fight; [Sanity](resource-management.md#sanity) models a character's mental stability.
- **Related examples:** [Mixer #144](https://davidnorman.dev/game-mixer/cards/144.png).

### Progress Clocks

Segmented tracks that fill toward an outcome, advancing with successes or failures.

- **Say this to an AI:** "Add a six-segment alarm clock that fills on failed stealth checks and triggers lockdown when full."
- **Apply:** Use in narrative and heist games to show escalating danger.
- **Check:** Clocks advance on the defined events, trigger at completion, and are visible to players when intended.
- **Distinguish:** Progress Clocks track progress toward an event; [Escalating Quota](time-and-action-structure.md#escalating-quota) is a rising requirement.
- **Related examples:** [Mixer #147](https://davidnorman.dev/game-mixer/cards/147.png).

### Battle Escape

Attempting to flee combat, with chances of failure and consequences.

- **Say this to an AI:** "Let the party attempt escape with a chance based on speed, and give enemies a free attack if escape fails."
- **Apply:** Use to give players an option to avoid unwinnable fights at a risk.
- **Check:** Escape chance follows the formula, failures apply consequences, and boss fights block escape if designed.
- **Distinguish:** Battle Escape leaves combat; [Extraction Point](space-and-position.md#extraction-point) leaves a map with rewards.
- **Related examples:** [Mixer #132](https://davidnorman.dev/game-mixer/cards/132.png).
