# Information and Hidden State

How players perceive, discover, hide, and communicate information: reading the world through vision, maps, and clues, and secrets, signals, and deception between players. In David Norman's Game Mechanic Mixer this family covers rules 301–350: *Reading the world* (301–325) and *Secrets and signals* (326–350). Family sheet: [guide/07.png](https://davidnorman.dev/game-mixer/guide/07.png) (linked, not copied; see [source material](source-material.md)).

## Reading the world

### Fog of War

Hiding unexplored or currently unseen areas of the map, revealing them as units explore.

- **Say this to an AI:** "Hide unexplored tiles completely, show explored but unobserved tiles dimmed, and reveal tiles within unit vision."
- **Apply:** Use to make scouting and exploration meaningful.
- **Check:** Visibility updates with unit positions, explored memory persists as designed, and hidden enemies are not revealed.
- **Distinguish:** Fog of War hides map areas; [Vision Cone](information-and-hidden-state.md#line-of-sight-and-vision-cones) defines what a unit can see. Mixer #304.

### Line of Sight and Vision Cones

Visibility determined by direction, distance, and obstructions, often shown as cones.

- **Say this to an AI:** "Give guards vision cones blocked by walls, and raise alertness when the player enters a cone."
- **Apply:** Use in stealth games to make positioning matter.
- **Check:** Vision is blocked by obstacles, cone angles and ranges match design, and detection triggers correctly.
- **Distinguish:** Line of Sight and Vision Cones define individual perception; [Fog of War](information-and-hidden-state.md#fog-of-war) hides areas on the map. Mixer #305.

### Auto-Mapping

Automatically recording explored areas on a map, sometimes requiring an action or item.

- **Say this to an AI:** "Reveal map rooms as the player explores, and require resting at a bench to update the map with newly explored rooms."
- **Apply:** Use to support navigation without removing discovery.
- **Check:** Explored areas are recorded, update conditions work, and the map matches the world.
- **Distinguish:** Auto-Mapping records exploration; [Fog of War](information-and-hidden-state.md#fog-of-war) controls visibility. Mixer #303.

### Telegraphing

Cues that warn players about upcoming threats, attacks, or intentions before they happen.

- **Say this to an AI:** "Show enemy intent icons before their turn, and play a wind-up animation before heavy attacks."
- **Apply:** Use to make threats readable and fair.
- **Check:** Cues appear before the threat with enough time to react, and match the actual outcome.
- **Distinguish:** Telegraphing signals upcoming actions; [Outcome Preview](information-and-hidden-state.md#outcome-preview) shows predicted results of the player's own actions. See [Readability / telegraphing](https://github.com/vandigient/game-vocab-skills/blob/main/game-vocab/references/game-feel.md#readability--telegraphing) in game-vocab-skills. Mixer #314.

### Outcome Preview

Showing the likely result of an action before committing, such as hit chance or damage.

- **Say this to an AI:** "Before confirming an attack, show hit chance, expected damage, and possible counterattacks."
- **Apply:** Use in tactics games to support informed decisions.
- **Check:** Previews match actual calculations, and hidden information is not revealed unintentionally.
- **Distinguish:** Outcome Preview forecasts the player's action; [Telegraphing](information-and-hidden-state.md#telegraphing) warns about others' actions. Mixer #315.

### Scouting

Gathering information ahead of action, sometimes through expendable units, ghosts, or previews.

- **Say this to an AI:** "Let players send a scout drone to reveal rooms, and show ghosts of previous failed runs to hint at traps."
- **Apply:** Use to reward preparation.
- **Check:** Scouting reveals only intended information, and scout limits apply.
- **Distinguish:** Scouting gathers information actively; [Auto-Mapping](information-and-hidden-state.md#auto-mapping) records what was explored. Mixer #301, #302.

### Item Identification

Discovering what an unknown item does through use, testing, or clues such as price.

- **Say this to an AI:** "Randomize potion appearances each run, and identify them when used, sold, or identified by scroll."
- **Apply:** Use to add discovery and risk.
- **Check:** Identifications persist for the run, appearances map consistently, and clues correlate as designed.
- **Distinguish:** Item Identification reveals item properties; [Hidden Stats](information-and-hidden-state.md#hidden-stats) are concealed values of known things. Mixer #316.

### Hidden Stats

Values that affect outcomes but are not directly shown, such as individual potential.

- **Say this to an AI:** "Assign hidden individual values that affect stat growth, and let an NPC hint at their quality."
- **Apply:** Use to add depth and discovery.
- **Check:** Hidden stats affect outcomes correctly, and hints reflect them accurately.
- **Distinguish:** Hidden Stats are concealed values; [Item Identification](information-and-hidden-state.md#item-identification) reveals unknown items. Mixer #317.

### Hint System

Optional help that guides stuck players, sometimes earned or limited.

- **Say this to an AI:** "Offer tiered hints that players unlock by spending hint tokens, from vague nudges to explicit solutions."
- **Apply:** Use to reduce frustration without spoiling puzzles.
- **Check:** Hints are relevant to the current puzzle, costs apply, and hints escalate in specificity.
- **Distinguish:** A Hint System provides help; [Deduction](puzzle-and-pattern.md#deduction) is solving from clues. Mixer #323.

## Secrets and signals

### Hidden Information

Information known to some players but not others, such as face-down cards or secret roles.

- **Say this to an AI:** "Keep each player's hand hidden from opponents, and reveal cards only when played."
- **Apply:** Use to create uncertainty and bluffing.
- **Check:** Hidden information is not leaked through UI, logs, or timing, and reveals happen at the right moments.
- **Distinguish:** Hidden Information is concealed from some players; [Fog of War](information-and-hidden-state.md#fog-of-war) hides the world from everyone until explored. Mixer #332, #333.

### Bluffing

Misleading others about hidden information through claims, bets, or behavior.

- **Say this to an AI:** "Let players claim any card when playing face down, and let opponents challenge claims, penalizing the liar or the wrong challenger."
- **Apply:** Use in social and card games.
- **Check:** Claims can be challenged, outcomes penalize correctly, and hidden information is revealed on challenge.
- **Distinguish:** Bluffing misleads about hidden information; [Betting and Wagering](chance-and-risk.md#betting-and-wagering) stakes resources. Mixer #339.

### Hidden Roles and Traitors

Secret roles assigned to players, including traitors who secretly work against the group.

- **Say this to an AI:** "Assign one hidden traitor among the crew, give the traitor sabotage actions, and let others deduce through behavior."
- **Apply:** Use in social deduction games.
- **Check:** Roles are assigned secretly, role abilities work, and win conditions match roles.
- **Distinguish:** Hidden Roles and Traitors assign secret allegiances; [Bluffing](information-and-hidden-state.md#bluffing) is deceptive behavior. Mixer #335, #336, #337.

### Secret Objectives

Private goals that players pursue alongside shared goals.

- **Say this to an AI:** "Deal each player a secret objective card, and score it at the end without revealing it earlier."
- **Apply:** Use to add hidden agendas.
- **Check:** Objectives stay private, scoring evaluates them correctly, and they do not conflict unfairly.
- **Distinguish:** Secret Objectives are private goals; [Hidden Roles and Traitors](information-and-hidden-state.md#hidden-roles-and-traitors) are private identities. Mixer #334.

### Limited Communication

Restrictions on how players can communicate, such as one clue, gestures, or constrained words.

- **Say this to an AI:** "Allow only one-word clues per round, and forbid pointing or gestures."
- **Apply:** Use in cooperative games to make communication the challenge.
- **Check:** Communication limits are enforced, and allowed communication works.
- **Distinguish:** Limited Communication restricts channels; [Clue Giving](information-and-hidden-state.md#clue-giving) is giving hints within rules. Mixer #342, #350.

### Clue Giving

Providing hints that help teammates identify targets without revealing too much.

- **Say this to an AI:** "Let the clue giver say one word and a number indicating how many words relate to it."
- **Apply:** Use in word and association games.
- **Check:** Clues follow constraints, and guesses are resolved correctly.
- **Distinguish:** Clue Giving provides hints; [Limited Communication](information-and-hidden-state.md#limited-communication) restricts communication generally. Mixer #343.

### Asymmetric Information

Different players knowing different things and needing to share or interpret information.

- **Say this to an AI:** "Give one player the manual and the other the device, and require verbal instructions to defuse it."
- **Apply:** Use in cooperative puzzles.
- **Check:** Each player sees only their information, and success depends on communication.
- **Distinguish:** Asymmetric Information splits knowledge between players; [Hidden Information](information-and-hidden-state.md#hidden-information) conceals information generally. Mixer #344, #345, #346, #347.

### Tells

Observable behaviors that unintentionally reveal hidden information.

- **Say this to an AI:** "Add subtle tells, like a spy glancing at a target, that observant players can notice."
- **Apply:** Use in social stealth games.
- **Check:** Tells appear under the intended conditions and are noticeable but not obvious.
- **Distinguish:** Tells leak information through behavior; [Bluffing](information-and-hidden-state.md#bluffing) intentionally misleads. Mixer #328.

### Disguise

Appearing as someone or something else to avoid detection or gain access.

- **Say this to an AI:** "Let the player wear disguises that grant access to restricted areas, and let suspicious actions blow the disguise."
- **Apply:** Use in stealth and social infiltration.
- **Check:** Disguises grant intended permissions, detection rules apply, and suspicious behavior is recognized.
- **Distinguish:** Disguise conceals identity; [Hidden Roles and Traitors](information-and-hidden-state.md#hidden-roles-and-traitors) conceal allegiance. Mixer #090, #329.

### Proximity Communication

Communication whose availability or clarity depends on distance or location.

- **Say this to an AI:** "Use proximity voice chat where volume falls with distance, and muffle voices through walls."
- **Apply:** Use in multiplayer games for immersion and tactics.
- **Check:** Audio attenuates with distance, and channel limits apply.
- **Distinguish:** Proximity Communication depends on distance; [Limited Communication](information-and-hidden-state.md#limited-communication) restricts communication by rules. Mixer #349.

### Ping and Marker Communication

Nonverbal signals placed in the world to communicate locations or intentions.

- **Say this to an AI:** "Let players ping locations and items, show pings to teammates, and rate-limit pings."
- **Apply:** Use for quick team communication.
- **Check:** Pings appear at the intended location, are visible to the right players, and expire.
- **Distinguish:** Ping and Marker Communication signals through markers; [Clue Giving](information-and-hidden-state.md#clue-giving) gives verbal or symbolic hints. Mixer #348.
