# Space and Position

How movement, position, and spatial relationships create play: traversal and physics, perspective and topology tricks, and placement, territory, and control of space. In David Norman's Game Mechanic Mixer this family covers rules 051–100: *Movement and traversal* (051–075) and *Placement and control* (076–100). Family sheet: [guide/02.png](https://davidnorman.dev/game-mixer/guide/02.png) (linked, not copied; see [source material](source-material.md)).

## Movement and traversal

### Gravity Manipulation

Changing the direction or strength of gravity for the player, objects, or the whole world.

- **Say this to an AI:** "Let the player flip gravity so down becomes up, swap floor and ceiling collision roles, and keep the camera readable during the flip."
- **Apply:** Use to reframe platforming and puzzles around which surfaces are reachable.
- **Check:** Gravity changes apply to the intended bodies, landings and controls stay consistent with the new direction, and the camera does not disorient unintentionally.
- **Distinguish:** Gravity Manipulation changes which way things fall; [World Rotation](space-and-position.md#world-rotation) turns the level itself.
- **Related examples:** [Mixer #052](https://davidnorman.dev/game-mixer/cards/052.png), [Mixer #066](https://davidnorman.dev/game-mixer/cards/066.png).

### World Rotation

Rotating the level or viewpoint so that walls become floors and new paths open.

- **Say this to an AI:** "Rotate the whole level 90 degrees on input, recompute which surfaces count as ground, and keep objects settled after rotation."
- **Apply:** Use in puzzle platformers where orientation changes connectivity.
- **Check:** After each rotation, collision and grounding match the new orientation, and objects do not clip through geometry.
- **Distinguish:** World Rotation turns the environment; [Gravity Manipulation](space-and-position.md#gravity-manipulation) changes the pull without necessarily turning the level.
- **Related examples:** [Mixer #062](https://davidnorman.dev/game-mixer/cards/062.png), [Mixer #066](https://davidnorman.dev/game-mixer/cards/066.png).

### Grappling

Attaching to surfaces or objects with a hook, rope, or tether to pull, swing, or launch.

- **Say this to an AI:** "Add a grapple that attaches to marked surfaces, pulls the player toward the anchor or swings under gravity, and releases with preserved momentum."
- **Apply:** Use to add verticality and momentum-based movement.
- **Check:** The grapple attaches only to valid targets, rope length and swing physics behave consistently, and release keeps the intended velocity.
- **Distinguish:** Grappling pulls or swings the user toward an anchor; [Momentum Conservation](space-and-position.md#momentum-conservation) is the broader rule that speed carries through transitions.
- **Related examples:** [Mixer #054](https://davidnorman.dev/game-mixer/cards/054.png).

### Free Climbing

Climbing arbitrary surfaces, often with a stamina or grip limit, instead of following fixed ladders or ledges.

- **Say this to an AI:** "Allow climbing on any surface tagged climbable, drain grip stamina while climbing, and make the player fall when stamina reaches zero."
- **Apply:** Use for large creatures, cliffs, and open traversal where routes are chosen by the player.
- **Check:** Climbing works only on valid surfaces, stamina drains and recovers as designed, and the player cannot climb forever.
- **Distinguish:** Free Climbing traverses surfaces with a resource limit; [Stamina](resource-management.md#stamina) is the resource itself.
- **Related examples:** [Mixer #055](https://davidnorman.dev/game-mixer/cards/055.png).

### Momentum Conservation

Speed and direction carry through transitions such as portals, jumps, and launches, so entry velocity shapes the exit.

- **Say this to an AI:** "When the player enters a portal, preserve speed and map the velocity direction to the exit portal's orientation."
- **Apply:** Use to make traversal skillful and to enable tricks like flinging across gaps.
- **Check:** Exit speed equals entry speed unless modified, and direction transforms correctly with portal orientation.
- **Distinguish:** Momentum Conservation preserves velocity across transitions; [Inertial Movement](space-and-position.md#inertial-movement) is movement where thrust and drag dominate control.
- **Related examples:** [Mixer #058](https://davidnorman.dev/game-mixer/cards/058.png).

### Perspective Manipulation

Using viewpoint, scale, or images to change what is physically possible, such as making distant objects large or turning pictures into geometry.

- **Say this to an AI:** "Scale objects based on their apparent size from the camera, so picking up a distant object and moving closer makes it physically larger."
- **Apply:** Use in puzzle games that play with perception.
- **Check:** Perspective-driven changes follow the stated rule, collisions update with size, and the effect is reversible.
- **Distinguish:** Perspective Manipulation changes the world through viewpoint or images; [World Rotation](space-and-position.md#world-rotation) changes orientation.
- **Related examples:** [Mixer #057](https://davidnorman.dev/game-mixer/cards/057.png), [Mixer #059](https://davidnorman.dev/game-mixer/cards/059.png), [Mixer #063](https://davidnorman.dev/game-mixer/cards/063.png).

### Nested Spaces

Spaces contained inside other spaces, such as boxes inside boxes or worlds carried within objects, with rules for entering and leaving.

- **Say this to an AI:** "Let the player enter marked boxes, keep each inner world scaled and bounded, and return the player to the outer world at the exit."
- **Apply:** Use for recursive puzzles and layered worlds.
- **Check:** Entering and exiting nested spaces preserves the correct state at each level, and recursion depth is handled safely.
- **Distinguish:** Nested Spaces contain worlds within objects; [Wraparound Playfield](space-and-position.md#wraparound-playfield) connects edges of one space.
- **Related examples:** [Mixer #060](https://davidnorman.dev/game-mixer/cards/060.png), [Mixer #061](https://davidnorman.dev/game-mixer/cards/061.png).

### Wraparound Playfield

Edges of the play area connect to opposite edges, so leaving one side re-enters from the other.

- **Say this to an AI:** "Wrap the playfield horizontally and vertically, so moving past the left edge appears on the right at the same height."
- **Apply:** Use in arcade-style games and puzzles where edges should not be walls.
- **Check:** Crossing each edge places the entity at the opposite edge with velocity preserved, and rendering avoids visible jumps.
- **Distinguish:** A Wraparound Playfield connects opposite edges; [Nested Spaces](space-and-position.md#nested-spaces) connect separate contained spaces.
- **Related examples:** [Mixer #067](https://davidnorman.dev/game-mixer/cards/067.png).

### Inertial Movement

Movement governed by thrust, mass, and drag, where stopping and turning require counter-thrust.

- **Say this to an AI:** "Use Newtonian movement in zero gravity: thrust adds velocity, there is no automatic braking, and rotation uses separate thrusters."
- **Apply:** Use for space, underwater, or slippery movement where planning momentum matters.
- **Check:** Velocity persists without input, thrust changes velocity as expected, and collisions transfer momentum plausibly.
- **Distinguish:** Inertial Movement is momentum-driven control; [Momentum Conservation](space-and-position.md#momentum-conservation) is about carrying speed through transitions.
- **Related examples:** [Mixer #068](https://davidnorman.dev/game-mixer/cards/068.png).

### Slipstreaming

Gaining speed by traveling in the low-drag wake behind another moving object.

- **Say this to an AI:** "Give racers a speed boost while they stay directly behind another racer within a set distance for at least one second."
- **Apply:** Use in racing games to reward positioning and create overtaking opportunities.
- **Check:** The boost applies only inside the wake zone after the required time, and ends when the racer leaves it.
- **Distinguish:** Slipstreaming gains speed from another racer's wake; [Rubber Banding](chance-and-risk.md#rubber-banding) adjusts performance based on race position.
- **Related examples:** [Mixer #069](https://davidnorman.dev/game-mixer/cards/069.png).

### Terrain Shaping

Changing the terrain itself, such as raising land, digging, or damming water, to alter movement and space.

- **Say this to an AI:** "Let the player raise and lower terrain with a brush, update navigation and water flow after each change, and limit the amount of terrain that can be moved."
- **Apply:** Use in god games, sandboxes, and strategy where the landscape is a tool.
- **Check:** Terrain edits update collision, pathfinding, and fluids, and limits on shaping are enforced.
- **Distinguish:** Terrain Shaping changes the ground; [Path Manipulation](space-and-position.md#path-manipulation) changes routes by placing obstacles.
- **Related examples:** [Mixer #071](https://davidnorman.dev/game-mixer/cards/071.png), [Mixer #072](https://davidnorman.dev/game-mixer/cards/072.png).

### Sequence Breaking

Reaching areas or goals earlier than intended by using abilities, glitches, or clever movement in unintended ways.

- **Say this to an AI:** "Check that the bomb jump can reach the upper ledge early, and decide whether to support that route or block it."
- **Apply:** Use when designing ability gating, speedrun-friendly levels, or progression locks.
- **Check:** Intended routes remain possible, and unintended routes are either supported without breaking progression or deliberately prevented.
- **Distinguish:** Sequence Breaking bypasses intended order; [Lock and Key](puzzle-and-pattern.md#lock-and-key) gates progress behind required items.
- **Related examples:** [Mixer #056](https://davidnorman.dev/game-mixer/cards/056.png).

### Alternate Routes

Multiple paths through a space, such as vents, rooftops, or disguises, that reach the same goal in different ways.

- **Say this to an AI:** "Design the compound with at least three entry routes: front gate, side vent, and rooftop, each with different risks."
- **Apply:** Use in stealth and immersive games to support player choice.
- **Check:** Each route is reachable and leads to the objective, and no single route is strictly required.
- **Distinguish:** Alternate Routes are different paths to a goal; [Sequence Breaking](space-and-position.md#sequence-breaking) skips intended progression.
- **Related examples:** [Mixer #075](https://davidnorman.dev/game-mixer/cards/075.png).

## Placement and control

### Spatial Inventory

An inventory where item shapes and positions on a grid matter, so packing and adjacency affect what fits and what works.

- **Say this to an AI:** "Use a grid inventory where each item has a shape, items can be rotated, and adjacent matching items grant bonuses."
- **Apply:** Use to make inventory management a puzzle.
- **Check:** Items occupy their shapes, overlaps are rejected, rotation works, and adjacency bonuses count only touching items.
- **Distinguish:** Spatial Inventory cares about placement inside storage; [Inventory and Encumbrance](resource-management.md#inventory-and-encumbrance) cares about capacity and weight.
- **Related examples:** [Mixer #077](https://davidnorman.dev/game-mixer/cards/077.png), [Mixer #078](https://davidnorman.dev/game-mixer/cards/078.png).

### Adjacency Bonus

A benefit or penalty based on what is next to something, such as neighboring crops, buildings, or items.

- **Say this to an AI:** "Give sprinklers a radius, and give flowers a growth bonus for each different flower type within two tiles."
- **Apply:** Use in building, farming, and puzzle games to reward careful placement.
- **Check:** Bonuses count the correct neighbors within range, stack as designed, and update when neighbors change.
- **Distinguish:** An Adjacency Bonus depends on neighbors; [Build Radius and Coverage](space-and-position.md#build-radius-and-coverage) defines the area a structure serves or allows.
- **Related examples:** [Mixer #079](https://davidnorman.dev/game-mixer/cards/079.png).

### Build Radius and Coverage

An area around a structure within which building is allowed or a service is provided.

- **Say this to an AI:** "Allow new buildings only within the radius of a powered pylon, and disable buildings whose pylon loses power."
- **Apply:** Use in strategy and city builders to shape expansion.
- **Check:** Placement outside coverage is rejected, coverage updates when sources change, and overlapping coverage is handled as designed.
- **Distinguish:** Build Radius and Coverage defines a served area; [Adjacency Bonus](space-and-position.md#adjacency-bonus) rewards nearby combinations.
- **Related examples:** [Mixer #080](https://davidnorman.dev/game-mixer/cards/080.png), [Mixer #081](https://davidnorman.dev/game-mixer/cards/081.png).

### Supply Lines

Connections that carry resources to units or bases, which can be cut to weaken them.

- **Say this to an AI:** "Trace supply from headquarters along friendly railways and roads, and apply penalties to units that are out of supply."
- **Apply:** Use in strategy and wargames to make logistics a target.
- **Check:** Supply connectivity updates when routes are cut, and unsupplied units receive the stated penalties.
- **Distinguish:** Supply Lines connect sources to consumers; [Build Radius and Coverage](space-and-position.md#build-radius-and-coverage) is a local area around a structure.
- **Related examples:** [Mixer #082](https://davidnorman.dev/game-mixer/cards/082.png).

### Path Manipulation

Shaping the route enemies or units must follow by placing obstacles, towers, or terrain.

- **Say this to an AI:** "Let players place towers on a grid, recompute enemy paths after each placement, and prevent placements that fully block the path."
- **Apply:** Use in tower defense and maze-building games.
- **Check:** Paths update after placement, full blocks are rejected, and enemies follow the new shortest route.
- **Distinguish:** Path Manipulation changes routes with obstacles; [Terrain Shaping](space-and-position.md#terrain-shaping) changes the ground itself.
- **Related examples:** [Mixer #083](https://davidnorman.dev/game-mixer/cards/083.png).

### Shrinking Play Area

A safe zone that shrinks over time, forcing players closer together.

- **Say this to an AI:** "Shrink the safe zone in phases, damage players outside it, and show the next zone before it closes."
- **Apply:** Use in battle royale and survival modes to force encounters.
- **Check:** The zone shrinks on schedule, damage applies only outside it, and the next zone is previewed.
- **Distinguish:** A Shrinking Play Area reduces available space over time; [Area Control](space-and-position.md#area-control) scores who holds regions.
- **Related examples:** [Mixer #084](https://davidnorman.dev/game-mixer/cards/084.png).

### Zone of Control

An area around a unit that restricts enemy movement, such as stopping enemies who enter adjacent tiles.

- **Say this to an AI:** "Give each unit a zone of control over adjacent tiles, and stop enemy movement when it enters one of those tiles."
- **Apply:** Use in tactics games to make blocking and positioning meaningful.
- **Check:** Movement stops on entering controlled tiles, exceptions such as flying units work, and zones update when units move.
- **Distinguish:** Zone of Control restricts movement near units; [Area Control](space-and-position.md#area-control) is about holding territory for score or advantage.
- **Related examples:** [Mixer #092](https://davidnorman.dev/game-mixer/cards/092.png).

### Facing and Formation

Direction and arrangement of units matter, such as facing affecting defense or rows determining which abilities work.

- **Say this to an AI:** "Track each unit's facing, give a defense bonus against frontal attacks, and restrict abilities by party row."
- **Apply:** Use in tactics and party RPGs to add positional depth.
- **Check:** Facing updates after actions, directional bonuses apply correctly, and row restrictions match ability rules.
- **Distinguish:** Facing and Formation concerns orientation and arrangement; [Zone of Control](space-and-position.md#zone-of-control) concerns movement restriction.
- **Related examples:** [Mixer #093](https://davidnorman.dev/game-mixer/cards/093.png), [Mixer #094](https://davidnorman.dev/game-mixer/cards/094.png).

### Cover

Positions or objects that protect from attacks, often requiring the player to expose themselves to act.

- **Say this to an AI:** "Let the player duck behind cover to avoid fire and reload, and expose them only while peeking to shoot."
- **Apply:** Use in shooters and tactics to create risk around exposure.
- **Check:** Cover blocks the intended attacks, peeking exposes the player, and cover can be destroyed if designed to be.
- **Distinguish:** Cover protects from attacks; [Zone of Control](space-and-position.md#zone-of-control) limits movement.
- **Related examples:** [Mixer #095](https://davidnorman.dev/game-mixer/cards/095.png).

### Area Control

Competing to hold, claim, or influence regions, lanes, or objectives, often scored over time.

- **Say this to an AI:** "Score each location for the side with more power there at the end of the round, and win the match by winning two locations."
- **Apply:** Use in competitive games where space is the objective.
- **Check:** Control is computed by the stated rule, ties are handled, and scoring updates when presence changes.
- **Distinguish:** Area Control rewards holding space; [Shrinking Play Area](space-and-position.md#shrinking-play-area) reduces space over time.
- **Related examples:** [Mixer #085](https://davidnorman.dev/game-mixer/cards/085.png), [Mixer #097](https://davidnorman.dev/game-mixer/cards/097.png), [Mixer #098](https://davidnorman.dev/game-mixer/cards/098.png), [Mixer #099](https://davidnorman.dev/game-mixer/cards/099.png).

### Extraction Point

A location where players leave a dangerous area with what they have gathered, often under time or threat pressure.

- **Say this to an AI:** "Open extraction points at set times, require players to stay in the zone for 20 seconds, and lose carried loot if they die before extracting."
- **Apply:** Use in extraction games to create tension between greed and safety.
- **Check:** Extraction succeeds only after the required conditions, loot is kept only on success, and extraction availability follows its schedule.
- **Distinguish:** An Extraction Point secures rewards by leaving; [Push Your Luck](chance-and-risk.md#push-your-luck) is the decision to keep risking more.
- **Related examples:** [Mixer #100](https://davidnorman.dev/game-mixer/cards/100.png).
