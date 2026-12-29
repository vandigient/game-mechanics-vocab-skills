# Resource Management

How resources are gained, spent, stored, and lost: supplies and survival resources carried through play, and the economies, production, and costs that shape longer-term decisions. In David Norman's Game Mechanic Mixer this family covers rules 201–250: *Field supplies* (201–225) and *Running an economy* (226–250). Family sheet: [guide/05.png](https://davidnorman.dev/game-mixer/guide/05.png) (linked, not copied; see [source material](source-material.md)).

## Field supplies

### Stamina

A resource spent on exertion such as sprinting, climbing, or attacking, which recovers over time.

- **Say this to an AI:** "Drain stamina while sprinting and climbing, regenerate it after a short delay, and slow the player when stamina is empty."
- **Apply:** Use to pace movement and combat.
- **Check:** Stamina drains and regenerates at the intended rates, and empty stamina applies the designed limits.
- **Distinguish:** Stamina limits exertion; [Combat Stamina](action-resolution.md#combat-stamina) is its combat-specific form.
- **Related examples:** [Mixer #201](https://davidnorman.dev/game-mixer/cards/201.png), [Mixer #202](https://davidnorman.dev/game-mixer/cards/202.png).

### Ammunition and Reloading

Limited shots that must be replenished, with reload timing and methods creating vulnerability or opportunity.

- **Say this to an AI:** "Give the gun six rounds, require a reload that takes 1.5 seconds, and refill ammo instantly when the player stomps an enemy."
- **Apply:** Use to create rhythm and risk in shooting.
- **Check:** Ammo decreases per shot, reloads take the designed time, and special reload conditions work.
- **Distinguish:** Ammunition and Reloading manages shots; [Limited Uses](resource-management.md#limited-uses) covers consumable charges generally.
- **Related examples:** [Mixer #203](https://davidnorman.dev/game-mixer/cards/203.png), [Mixer #204](https://davidnorman.dev/game-mixer/cards/204.png), [Mixer #207](https://davidnorman.dev/game-mixer/cards/207.png).

### Limited Uses

Items or abilities with a finite number of charges, sometimes restored by specific actions.

- **Say this to an AI:** "Give healing items three charges, restore one charge after resting at a checkpoint, and show remaining charges."
- **Apply:** Use to make consumables strategic.
- **Check:** Charges decrease on use, restoration follows rules, and empty items cannot be used.
- **Distinguish:** Limited Uses tracks charges; [Usage Die](resource-management.md#usage-die) tracks depletion probabilistically.
- **Related examples:** [Mixer #211](https://davidnorman.dev/game-mixer/cards/211.png).

### Usage Die

A die representing a supply that may shrink when rolled, depleting probabilistically.

- **Say this to an AI:** "Represent torches with a d8 usage die, roll after each use, and step the die down on a 1 or 2."
- **Apply:** Use in tabletop-style games to simplify tracking.
- **Check:** Die steps follow results, and depletion occurs when the smallest die rolls down.
- **Distinguish:** A Usage Die depletes randomly; [Limited Uses](resource-management.md#limited-uses) depletes by fixed counts.
- **Related examples:** [Mixer #216](https://davidnorman.dev/game-mixer/cards/216.png).

### Recoverable Health

Health lost to damage that can be regained by acting aggressively soon after.

- **Say this to an AI:** "After taking damage, show recoverable health that drains over time, and restore it when the player hits enemies."
- **Apply:** Use to reward aggression after being hit.
- **Check:** Recoverable health decays, attacks restore the designed amount, and healing cannot exceed the recoverable portion.
- **Distinguish:** Recoverable Health rewards counterattacking; [Health as Currency](resource-management.md#health-as-currency) spends health for benefits.
- **Related examples:** [Mixer #210](https://davidnorman.dev/game-mixer/cards/210.png).

### Health as Currency

Spending health or maximum health to buy items, powers, or advantages.

- **Say this to an AI:** "Let devil deals cost heart containers instead of coins, and reduce maximum health accordingly."
- **Apply:** Use to create meaningful sacrifice.
- **Check:** Costs reduce health as designed, purchases fail if health is insufficient, and death occurs if health reaches zero.
- **Distinguish:** Health as Currency spends health for benefits; [Recoverable Health](resource-management.md#recoverable-health) regains lost health through aggression.
- **Related examples:** [Mixer #212](https://davidnorman.dev/game-mixer/cards/212.png).

### Sanity

A mental stability resource that drops under stress or horror and causes distortions or penalties.

- **Say this to an AI:** "Lower sanity in darkness and near monsters, and trigger hallucinations and control distortions at low sanity."
- **Apply:** Use in horror and survival games.
- **Check:** Sanity changes follow events, effects scale with sanity level, and recovery works.
- **Distinguish:** Sanity models mental state; [Morale and Rout](action-resolution.md#morale-and-rout) models willingness to fight.
- **Related examples:** [Mixer #205](https://davidnorman.dev/game-mixer/cards/205.png), [Mixer #213](https://davidnorman.dev/game-mixer/cards/213.png).

### Inventory and Encumbrance

Limits on what can be carried, by slots, weight, or balance, affecting movement.

- **Say this to an AI:** "Limit carried weight, slow movement as load increases, and make unbalanced cargo harder to carry."
- **Apply:** Use to make carrying decisions meaningful.
- **Check:** Capacity limits are enforced, penalties scale with load, and items can be dropped.
- **Distinguish:** Inventory and Encumbrance limits carrying; [Spatial Inventory](space-and-position.md#spatial-inventory) makes placement within storage matter.
- **Related examples:** [Mixer #217](https://davidnorman.dev/game-mixer/cards/217.png).

### Spoilage and Decay

Resources that lose value or disappear over time unless preserved or used.

- **Say this to an AI:** "Give food a freshness timer, spoil it when the timer ends, and slow spoilage in cold storage."
- **Apply:** Use to create pressure to use resources.
- **Check:** Spoilage timers advance, preservation slows them, and spoiled items change as designed.
- **Distinguish:** Spoilage and Decay degrades resources; [Structure Decay](resource-management.md#structure-decay) degrades buildings.
- **Related examples:** [Mixer #218](https://davidnorman.dev/game-mixer/cards/218.png).

### Metacurrency

A special resource spent to alter outcomes, such as rerolling dice or changing fate.

- **Say this to an AI:** "Give players inspiration points that can be spent to reroll a failed check, and award them for roleplay."
- **Apply:** Use to give players limited control over chance.
- **Check:** Spending consumes the currency, effects apply, and earning follows rules.
- **Distinguish:** Metacurrency alters outcomes; [Reroll](chance-and-risk.md#reroll) is one common use.
- **Related examples:** [Mixer #214](https://davidnorman.dev/game-mixer/cards/214.png).

## Running an economy

### Sources and Sinks

Systems that introduce resources into the economy and remove them, keeping supply balanced.

- **Say this to an AI:** "List every gold source and sink, estimate flow per hour, and adjust sinks so inflation stays controlled."
- **Apply:** Use when balancing economies.
- **Check:** Resource totals over time stay within targets, and major sources and sinks are measurable.
- **Distinguish:** Sources and Sinks describe economy flow; [Escalating Costs](resource-management.md#escalating-costs) is one sink pattern.
- **Related examples:** [Mixer #232](https://davidnorman.dev/game-mixer/cards/232.png).

### Escalating Costs

Prices that rise with each purchase, slowing repeated buying.

- **Say this to an AI:** "Increase the cost of each generator by 15 percent per purchase."
- **Apply:** Use in incremental and strategy games to pace growth.
- **Check:** Costs follow the growth formula, and displayed prices match charged prices.
- **Distinguish:** Escalating Costs raise prices; [Escalating Quota](time-and-action-structure.md#escalating-quota) raises requirements.
- **Related examples:** [Mixer #230](https://davidnorman.dev/game-mixer/cards/230.png).

### Upkeep

Ongoing costs to maintain units, buildings, or populations.

- **Say this to an AI:** "Charge food upkeep per unit each day, and apply attrition if food runs out."
- **Apply:** Use to limit unchecked expansion.
- **Check:** Upkeep is charged on schedule, shortages apply penalties, and UI shows upkeep.
- **Distinguish:** Upkeep is recurring maintenance cost; [Structure Decay](resource-management.md#structure-decay) degrades unmaintained structures.
- **Related examples:** [Mixer #231](https://davidnorman.dev/game-mixer/cards/231.png), [Mixer #248](https://davidnorman.dev/game-mixer/cards/248.png).

### Income

Resources generated over time from properties, jobs, or investments.

- **Say this to an AI:** "Generate rent from owned shops each in-game day, capped at a maximum stored amount."
- **Apply:** Use to reward investment.
- **Check:** Income accrues on schedule, caps apply, and collection works.
- **Distinguish:** Income generates resources; [Idle Income](progression-and-capability.md#idle-income) continues while away.
- **Related examples:** [Mixer #232](https://davidnorman.dev/game-mixer/cards/232.png).

### Loans and Debt

Borrowing resources with repayment obligations, interest, or consequences.

- **Say this to an AI:** "Let players take loans to unlock upgrades, repay daily with interest, and block new loans until repaid."
- **Apply:** Use to let players trade future resources for present power.
- **Check:** Loan amounts, interest, and repayment schedules are correct, and defaults have consequences.
- **Distinguish:** Loans and Debt borrow from a system; [Trading](interaction-and-exchange.md#trading) exchanges between players.
- **Related examples:** [Mixer #234](https://davidnorman.dev/game-mixer/cards/234.png).

### Markets and Dynamic Pricing

Prices that change with supply, demand, or player actions.

- **Say this to an AI:** "Adjust commodity prices based on recent buy and sell volume, and show price history."
- **Apply:** Use in trading and economy games.
- **Check:** Prices respond to transactions as designed, and exploits like infinite loops are prevented.
- **Distinguish:** Markets and Dynamic Pricing change prices; [Auction and Bidding](interaction-and-exchange.md#auction-and-bidding) sets prices through bids.
- **Related examples:** [Mixer #236](https://davidnorman.dev/game-mixer/cards/236.png), [Mixer #239](https://davidnorman.dev/game-mixer/cards/239.png).

### Needs and Mood

Character needs such as hunger, rest, and comfort that affect mood and performance.

- **Say this to an AI:** "Track hunger, rest, and recreation, lower mood when needs are unmet, and trigger breakdowns at low mood."
- **Apply:** Use in colony simulations.
- **Check:** Needs decay and recover, mood reflects needs, and thresholds trigger behaviors.
- **Distinguish:** Needs and Mood model well-being; [Sanity](resource-management.md#sanity) models mental stability.
- **Related examples:** [Mixer #237](https://davidnorman.dev/game-mixer/cards/237.png).

### Resource Conversion

Transforming resources into other resources through recipes, production chains, or crafting.

- **Say this to an AI:** "Define recipes that convert ore into plates, allow alternate recipes, and show production rates."
- **Apply:** Use in crafting and factory games.
- **Check:** Conversions consume inputs and produce outputs correctly, and rates match recipes.
- **Distinguish:** Resource Conversion transforms resources; [Resource Gathering](resource-management.md#resource-gathering) obtains raw resources.
- **Related examples:** [Mixer #242](https://davidnorman.dev/game-mixer/cards/242.png).

### Resource Gathering

Collecting raw resources from the world, often gated by tools or skills.

- **Say this to an AI:** "Require the right tool tier to mine each ore, and drop resources when nodes are harvested."
- **Apply:** Use to structure progression around access.
- **Check:** Gathering requires the correct tools, yields are correct, and nodes deplete or respawn as designed.
- **Distinguish:** Resource Gathering obtains resources; [Resource Conversion](resource-management.md#resource-conversion) processes them.
- **Related examples:** [Mixer #243](https://davidnorman.dev/game-mixer/cards/243.png), [Mixer #250](https://davidnorman.dev/game-mixer/cards/250.png).

### Structure Decay

Buildings that deteriorate over time unless maintained.

- **Say this to an AI:** "Decay structures over time, let players repair them with materials, and destroy structures that reach zero durability."
- **Apply:** Use in survival games to require upkeep.
- **Check:** Decay progresses, repairs restore durability, and destruction occurs at zero.
- **Distinguish:** Structure Decay affects buildings; [Spoilage and Decay](resource-management.md#spoilage-and-decay) affects resources.
- **Related examples:** [Mixer #245](https://davidnorman.dev/game-mixer/cards/245.png).

### Catch-Up Mechanics

Giving trailing players resources or bonuses to keep them competitive.

- **Say this to an AI:** "Grant bonus gold for each consecutive loss, and remove the bonus after a win."
- **Apply:** Use to reduce runaway leads.
- **Check:** Bonuses apply to trailing players as designed and stop when conditions end.
- **Distinguish:** Catch-Up Mechanics grant resources to trailing players; [Rubber Banding](chance-and-risk.md#rubber-banding) adjusts performance or odds.
- **Related examples:** [Mixer #235](https://davidnorman.dev/game-mixer/cards/235.png).

### Between-Round Shop

A purchasing step between rounds where players buy units, items, or upgrades.

- **Say this to an AI:** "After each round, open a shop with random offers, let players buy, sell, and reroll, then start the next round."
- **Apply:** Use in auto-battlers and roguelikes.
- **Check:** Shop offers, purchases, and rerolls follow rules, and purchases carry into the next round.
- **Distinguish:** A Between-Round Shop is a purchase phase; [Downtime Phase](time-and-action-structure.md#downtime-phase) is broader between-mission management.
- **Related examples:** [Mixer #229](https://davidnorman.dev/game-mixer/cards/229.png).
