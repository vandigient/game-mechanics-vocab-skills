# Narrative and Choice

How stories respond to players: dialogue, relationships, morality, and reputation, and branches, endings, and consequences that shape the narrative. In David Norman's Game Mechanic Mixer this family covers rules 451–500: *Dialogue and relationships* (451–475) and *Branches and consequences* (476–500). Family sheet: [guide/10.png](https://davidnorman.dev/game-mixer/guide/10.png) (linked, not copied; see [source material](source-material.md)).

## Dialogue and relationships

### Branching Dialogue

Conversations that split based on player choices, leading to different responses and outcomes.

- **Say this to an AI:** "Build dialogue trees where choices unlock or close later options, and track which topics have been discussed."
- **Apply:** Use to give players agency in conversations.
- **Check:** Choices lead to the intended branches, conditions gate options correctly, and no branch dead-ends unintentionally.
- **Distinguish:** Branching Dialogue splits conversations; [Dialogue Wheel](narrative-and-choice.md#dialogue-wheel) is one interface for choices. Mixer #451, #452, #457.

### Dialogue Wheel

A radial menu of dialogue options, often organized by tone or intent rather than exact wording.

- **Say this to an AI:** "Show dialogue choices on a wheel grouped by tone, with paraphrased options, and play the full line after selection."
- **Apply:** Use for fast, readable conversation choices.
- **Check:** Options map to intended lines, tone grouping is consistent, and timed choices expire correctly.
- **Distinguish:** A Dialogue Wheel presents choices by intent; [Branching Dialogue](narrative-and-choice.md#branching-dialogue) is the underlying structure. Mixer #455.

### Dialogue Skill Check

Dialogue options whose success depends on character stats, skills, or evidence.

- **Say this to an AI:** "Gate persuasion options behind speech skill, show the requirement, and branch differently on success or failure."
- **Apply:** Use to connect character builds to narrative.
- **Check:** Requirements are evaluated correctly, gated options display their requirements, and outcomes branch as designed.
- **Distinguish:** A Dialogue Skill Check gates speech by stats; [Skill Check](action-resolution.md#skill-check) resolves actions generally. Mixer #454, #456.

### Timed Dialogue

Dialogue choices that must be made within a time limit.

- **Say this to an AI:** "Give reply choices a five-second timer, and pick a default or silence response if time runs out."
- **Apply:** Use to add pressure and realism.
- **Check:** Timers run as designed, timeouts choose the intended fallback, and pausing behaves correctly.
- **Distinguish:** Timed Dialogue limits choice time; [Target Window](time-and-action-structure.md#target-window) limits action opportunities. Mixer #453.

### Morality System

Tracking moral choices along axes such as good and evil, affecting story, abilities, or appearance.

- **Say this to an AI:** "Track morality points for choices, shift alignment, and unlock abilities or endings based on alignment."
- **Apply:** Use to make moral choices consequential.
- **Check:** Choices adjust morality as designed, thresholds trigger effects, and morality is saved.
- **Distinguish:** A Morality System tracks ethical alignment; [Reputation and Factions](narrative-and-choice.md#reputation-and-factions) tracks standing with groups. Mixer #458, #459, #460, #461, #462, #463.

### Reputation and Factions

Standing with groups that changes with actions and affects access, prices, or hostility.

- **Say this to an AI:** "Track reputation per faction, adjust it for quests and crimes, and change faction behavior and prices based on standing."
- **Apply:** Use to make allegiances meaningful.
- **Check:** Reputation changes follow actions, thresholds change reactions, and conflicting factions respond appropriately.
- **Distinguish:** Reputation and Factions track standing with groups; [Relationship System](narrative-and-choice.md#relationship-system) tracks bonds with individuals. Mixer #464, #465, #466.

### Relationship System

Tracking bonds with individual characters, growing through interactions, gifts, and time.

- **Say this to an AI:** "Track friendship levels per character, increase them through conversations and gifts, and unlock scenes at thresholds."
- **Apply:** Use to build character connections.
- **Check:** Relationship values change as designed, thresholds unlock content, and neglect can reduce bonds if designed.
- **Distinguish:** A Relationship System tracks individual bonds; [Reputation and Factions](narrative-and-choice.md#reputation-and-factions) tracks group standing. Mixer #467, #468, #469, #470, #471.

### Player-Authored Goals

Goals, beliefs, or motives defined by the player that drive character behavior and rewards.

- **Say this to an AI:** "Let players write character beliefs, reward acting on them, and let players retire beliefs for advancement."
- **Apply:** Use in narrative RPGs to align mechanics with roleplay.
- **Check:** Goals are recorded, rewards trigger when goals are pursued, and retirement works.
- **Distinguish:** Player-Authored Goals are chosen by players; [Secret Objectives](information-and-hidden-state.md#secret-objectives) are assigned privately. Mixer #473, #474, #475.

## Branches and consequences

### Branching Narrative

A story that diverges into different paths based on choices or outcomes.

- **Say this to an AI:** "Model the story as a graph of scenes with branches, track choices as flags, and ensure each branch reaches an ending."
- **Apply:** Use to give choices narrative weight.
- **Check:** Branches follow flags, all paths are reachable as intended, and state carries across branches.
- **Distinguish:** Branching Narrative diverges story paths; [Branching Dialogue](narrative-and-choice.md#branching-dialogue) diverges conversations. Mixer #478, #479, #480.

### Route Lock

A commitment that fixes the story to a route, limiting access to other routes.

- **Say this to an AI:** "Lock the campaign route after the house choice, and prevent switching routes later."
- **Apply:** Use to make commitments meaningful and encourage replays.
- **Check:** Locks trigger at the intended point, locked routes are inaccessible, and saves preserve the lock.
- **Distinguish:** Route Lock commits to a path; [Multiple Endings](narrative-and-choice.md#multiple-endings) are different conclusions. Mixer #481, #482, #483, #484, #485.

### Multiple Endings

Different endings reached based on choices, performance, or conditions.

- **Say this to an AI:** "Define endings based on kill count, mercy choices, and key decisions, and evaluate conditions at the finale."
- **Apply:** Use to reward replay and reflect choices.
- **Check:** Ending conditions are evaluated correctly, priority handles overlapping conditions, and endings are reachable.
- **Distinguish:** Multiple Endings vary conclusions; [Route Lock](narrative-and-choice.md#route-lock) fixes paths earlier. Mixer #486, #487, #488, #490.

### Quest Consequences

Choices in quests that have later effects on characters, world state, or future quests.

- **Say this to an AI:** "Record quest decisions as world flags, and change later NPC availability and dialogue based on them."
- **Apply:** Use to make side content matter.
- **Check:** Flags persist, later content reads them correctly, and consequences are consistent.
- **Distinguish:** Quest Consequences affect later content; [Branching Narrative](narrative-and-choice.md#branching-narrative) structures story paths. Mixer #489.

### Save Awareness

The game recognizing saves, reloads, or resets, and reacting to them narratively.

- **Say this to an AI:** "Detect when the player reloads a save after a key death, and have a character comment on it."
- **Apply:** Use for meta-narrative effects.
- **Check:** Save and reload events are detected reliably, reactions trigger as designed, and data persists across sessions.
- **Distinguish:** Save Awareness reacts to saving behavior; for save compatibility, see [Save-data versioning / migration](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/production-quality.md#save-data-versioning--migration) in game-vocab-skills. Mixer #491, #492, #493, #494.

### Flashback

Revealing or playing past events, sometimes letting players retroactively establish preparations.

- **Say this to an AI:** "Let players spend stress to declare a flashback that explains how they prepared for a current obstacle."
- **Apply:** Use to skip planning or reveal story.
- **Check:** Flashbacks trigger at allowed times, costs apply, and established facts persist.
- **Distinguish:** A Flashback revisits the past; [Time Loop](time-and-action-structure.md#time-loop) repeats a span. Mixer #476, #498.

### Generated World History

Simulating history before play begins, leaving artifacts, events, and lore.

- **Say this to an AI:** "Simulate centuries of world history before the game starts, and record events in books and artifacts players can find."
- **Apply:** Use to create rich, unique worlds.
- **Check:** Generated history is consistent, artifacts reflect events, and seeds reproduce history.
- **Distinguish:** Generated World History creates backstory; [Procedural Generation](chance-and-risk.md#procedural-generation) creates content generally. Mixer #495, #496.

### Legacy Campaign

Campaigns where characters age, retire, or pass on, and successors inherit consequences.

- **Say this to an AI:** "Let heroes age between missions, retire them, and let descendants inherit traits and relationships."
- **Apply:** Use for generational stories.
- **Check:** Aging and inheritance follow rules, and legacy data persists.
- **Distinguish:** A Legacy Campaign passes consequences across generations; [Roguelike Meta-Progression](progression-and-capability.md#roguelike-meta-progression) persists upgrades across runs. Mixer #497.

### Shared Narration

Players jointly creating the story, taking turns or interrupting to steer it.

- **Say this to an AI:** "Let players take over narration by playing a matching card, and pass control according to rules."
- **Apply:** Use in storytelling games.
- **Check:** Control passes according to rules, and contributions are recorded.
- **Distinguish:** Shared Narration shares storytelling control; [Branching Narrative](narrative-and-choice.md#branching-narrative) follows authored branches. Mixer #499, #500.

### Environmental Storytelling

Conveying story through the environment, objects, and layout rather than exposition.

- **Say this to an AI:** "Tell the story of the abandoned camp through object placement, notes, and damage, without dialogue."
- **Apply:** Use to reward observation.
- **Check:** Environmental details are consistent with the story and discoverable.
- **Distinguish:** Environmental Storytelling tells story through space; [Investigation](puzzle-and-pattern.md#investigation) gathers evidence. Mixer #496.
