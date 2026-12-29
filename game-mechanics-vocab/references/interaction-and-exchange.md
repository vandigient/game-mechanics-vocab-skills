# Interaction and Exchange

How players deal with one another: trading, bargaining, alliances, and stakes, and cooperation, competition, and social play with friends and rivals. In David Norman's Game Mechanic Mixer this family covers rules 351–400: *Deals and stakes* (351–375) and *Friends and rivals* (376–400). Family sheet: [guide/08.png](https://davidnorman.dev/game-mixer/guide/08.png) (linked, not copied; see [source material](source-material.md)).

## Deals and stakes

### Trading

Exchanging items or resources between players, sometimes with conditions or costs.

- **Say this to an AI:** "Allow players to trade items in a two-sided trade window, confirm both sides, and evolve certain creatures only when traded."
- **Apply:** Use to encourage social exchange and collection.
- **Check:** Trades complete only after both confirm, items transfer atomically, and trade conditions apply.
- **Distinguish:** Trading exchanges goods; [Negotiation](interaction-and-exchange.md#negotiation) is the bargaining process.
- **Related examples:** [Mixer #363](https://davidnorman.dev/game-mixer/cards/363.png), [Mixer #364](https://davidnorman.dev/game-mixer/cards/364.png).

### Negotiation

Bargaining over terms, bundles, and concessions to reach an agreement.

- **Say this to an AI:** "Let players propose bundle trades, counteroffer, and accept or reject, with no fixed prices."
- **Apply:** Use in games where deals are player-driven.
- **Check:** Offers are visible to parties, acceptance executes the agreed exchange, and rejected offers change nothing.
- **Distinguish:** Negotiation sets terms; [Trading](interaction-and-exchange.md#trading) is the exchange itself.
- **Related examples:** [Mixer #352](https://davidnorman.dev/game-mixer/cards/352.png), [Mixer #360](https://davidnorman.dev/game-mixer/cards/360.png).

### Auction and Bidding

Selling to the highest bidder, with rules for bids, timers, and fees.

- **Say this to an AI:** "Run auctions where players bid on items, extend the timer on late bids, and charge a listing fee."
- **Apply:** Use for player markets and competitive acquisition.
- **Check:** Highest valid bid wins, fees apply, and ties follow rules.
- **Distinguish:** Auction and Bidding sets price by bids; [Markets and Dynamic Pricing](resource-management.md#markets-and-dynamic-pricing) sets prices by supply and demand.
- **Related examples:** [Mixer #361](https://davidnorman.dev/game-mixer/cards/361.png).

### Alliances and Truces

Agreements between players to cooperate or avoid conflict, which may be broken.

- **Say this to an AI:** "Let players form alliances with shared vision, and impose a reputation penalty for breaking a truce."
- **Apply:** Use in strategy and multiplayer games.
- **Check:** Alliance benefits apply to members, breaking rules trigger consequences, and status is visible as designed.
- **Distinguish:** Alliances and Truces are agreements; [Diplomacy](interaction-and-exchange.md#diplomacy) covers broader relations including war justification.
- **Related examples:** [Mixer #354](https://davidnorman.dev/game-mixer/cards/354.png).

### Diplomacy

Managing relations between factions or players through treaties, gifts, demands, and war declarations.

- **Say this to an AI:** "Track diplomatic relations, allow gifts to improve them, and require a casus belli to declare war without penalties."
- **Apply:** Use in grand strategy games.
- **Check:** Relation changes follow actions, treaty terms are enforced, and war penalties apply.
- **Distinguish:** Diplomacy manages relations; [Alliances and Truces](interaction-and-exchange.md#alliances-and-truces) are specific agreements.
- **Related examples:** [Mixer #353](https://davidnorman.dev/game-mixer/cards/353.png), [Mixer #355](https://davidnorman.dev/game-mixer/cards/355.png).

### Cooperate or Defect

Decisions where mutual cooperation benefits both, but defecting can exploit a cooperator.

- **Say this to an AI:** "Have two players secretly choose split or steal, split the pot if both split, give all to a sole stealer, and give nothing if both steal."
- **Apply:** Use to model trust and betrayal.
- **Check:** Payoffs follow the matrix, choices stay hidden until reveal, and repeated rounds track history.
- **Distinguish:** Cooperate or Defect is a trust dilemma; [Bluffing](information-and-hidden-state.md#bluffing) misleads about information.
- **Related examples:** [Mixer #359](https://davidnorman.dev/game-mixer/cards/359.png).

### Drafting

Selecting options from shared pools or passing offers, often in turn order.

- **Say this to an AI:** "Deal each player a hand, let each player choose one card and hand the remaining cards to the next player, repeating until hands are drafted."
- **Apply:** Use to create selection strategy and denial.
- **Check:** Picks and passes follow order, drafted cards leave the pool, and rounds end correctly.
- **Distinguish:** Drafting selects from shared offers; [Deckbuilding](chance-and-risk.md#deckbuilding) builds a deck over play.
- **Related examples:** [Mixer #369](https://davidnorman.dev/game-mixer/cards/369.png).

### Shared Pool

A common supply of items or units that players compete to acquire.

- **Say this to an AI:** "Use a shared pool with limited copies of each unit, so buying a copy reduces availability for others."
- **Apply:** Use to create competition over resources.
- **Check:** Pool counts decrease on purchase and return on sale, and empty pools block purchases.
- **Distinguish:** A Shared Pool is contested supply; [Drafting](interaction-and-exchange.md#drafting) selects from offers.
- **Related examples:** [Mixer #351](https://davidnorman.dev/game-mixer/cards/351.png).

### Gifting

Giving items or resources to others, sometimes with rewards for the giver.

- **Say this to an AI:** "Let clan members request and donate cards, and reward donors with currency."
- **Apply:** Use to encourage generosity and community.
- **Check:** Gifts transfer correctly, limits apply, and rewards are granted.
- **Distinguish:** Gifting transfers without exchange; [Trading](interaction-and-exchange.md#trading) exchanges both ways.
- **Related examples:** [Mixer #365](https://davidnorman.dev/game-mixer/cards/365.png).

### Loot Distribution

Rules for dividing rewards among a group, such as rolls, need/greed, or priority.

- **Say this to an AI:** "Distribute group loot by priority rolls, giving players who marked need priority over greed."
- **Apply:** Use in cooperative multiplayer.
- **Check:** Distribution follows priority rules, ties are resolved, and loot goes to one recipient.
- **Distinguish:** Loot Distribution divides group rewards; [Shared Pool](interaction-and-exchange.md#shared-pool) is contested supply.
- **Related examples:** [Mixer #367](https://davidnorman.dev/game-mixer/cards/367.png).

## Friends and rivals

### Cooperative Play

Players working together toward shared goals.

- **Say this to an AI:** "Design tasks that require two players to coordinate, like one chopping while the other cooks."
- **Apply:** Use to create teamwork.
- **Check:** Shared goals succeed through cooperation, and failures affect the team as designed.
- **Distinguish:** Cooperative Play shares goals; [Team Roles](interaction-and-exchange.md#team-roles) assigns complementary functions.
- **Related examples:** [Mixer #390](https://davidnorman.dev/game-mixer/cards/390.png).

### Team Roles

Distinct roles within a team that complement each other.

- **Say this to an AI:** "Define tank, healer, and damage roles, and match groups with one of each."
- **Apply:** Use to encourage interdependence.
- **Check:** Roles have distinct abilities, and group composition rules work.
- **Distinguish:** Team Roles divide functions; [Cooperative Play](interaction-and-exchange.md#cooperative-play) is working together generally.
- **Related examples:** [Mixer #385](https://davidnorman.dev/game-mixer/cards/385.png), [Mixer #391](https://davidnorman.dev/game-mixer/cards/391.png).

### Revive and Rescue

Helping downed teammates recover instead of losing them.

- **Say this to an AI:** "Put downed players into a crawl state, and let teammates revive them by holding interact for three seconds."
- **Apply:** Use to keep teams engaged after mistakes.
- **Check:** Downed players can be revived within limits, and failure to revive leads to elimination as designed.
- **Distinguish:** Revive and Rescue restores teammates; [Permadeath](progression-and-capability.md#permadeath) removes a character permanently.
- **Related examples:** [Mixer #392](https://davidnorman.dev/game-mixer/cards/392.png).

### Asynchronous Multiplayer

Interactions between players who are not online at the same time, through messages, ghosts, or traces.

- **Say this to an AI:** "Let players leave messages that appear in others' worlds asynchronously, and allow rating them."
- **Apply:** Use to create shared presence without live sessions.
- **Check:** Asynchronous content appears for others, persists, and moderation rules apply.
- **Distinguish:** Asynchronous Multiplayer connects players across time; [Ghost Data](interaction-and-exchange.md#ghost-data) is recorded performance data.
- **Related examples:** [Mixer #378](https://davidnorman.dev/game-mixer/cards/378.png), [Mixer #379](https://davidnorman.dev/game-mixer/cards/379.png).

### Ghost Data

Recorded performances replayed for others to race or compare against.

- **Say this to an AI:** "Record each race as ghost data, and let players race against friends' ghosts."
- **Apply:** Use for asynchronous competition.
- **Check:** Ghosts replay accurately, and comparisons are fair.
- **Distinguish:** Ghost Data replays performances for comparison; [Replay Interaction](time-and-action-structure.md#replay-interaction) uses replays as gameplay elements.
- **Related examples:** [Mixer #380](https://davidnorman.dev/game-mixer/cards/380.png).

### Leaderboards

Ranked lists of scores or times comparing players.

- **Say this to an AI:** "Submit scores to a leaderboard, show global and friends rankings, and reject invalid scores."
- **Apply:** Use to motivate competition.
- **Check:** Rankings sort correctly, ties follow rules, and invalid entries are rejected.
- **Distinguish:** Leaderboards rank performances; [Matchmaking and Rating](interaction-and-exchange.md#matchmaking-and-rating) pairs players by skill.
- **Related examples:** [Mixer #381](https://davidnorman.dev/game-mixer/cards/381.png).

### Matchmaking and Rating

Pairing players by skill ratings that change with results.

- **Say this to an AI:** "Assign skill ratings, update them after matches based on results and opponent rating, and match players within rating ranges."
- **Apply:** Use for fair competitive play.
- **Check:** Ratings update correctly, matches pair similar ratings, and search widens over time.
- **Distinguish:** Matchmaking and Rating pairs by skill; [Leaderboards](interaction-and-exchange.md#leaderboards) display rankings.
- **Related examples:** [Mixer #383](https://davidnorman.dev/game-mixer/cards/383.png).

### Player Invasion

Entering another player's game session to challenge or hinder them.

- **Say this to an AI:** "Allow invaders to enter a host's world, set invasion conditions, and reward the winner."
- **Apply:** Use to add unpredictable multiplayer conflict.
- **Check:** Invasions occur only under conditions, and outcomes apply rewards and penalties.
- **Distinguish:** Player Invasion enters another's session; [Summoning](interaction-and-exchange.md#summoning) invites help.
- **Related examples:** [Mixer #389](https://davidnorman.dev/game-mixer/cards/389.png).

### Summoning

Calling other players into your session for help.

- **Say this to an AI:** "Let players place summon signs that others can use to join as helpers, and send them home when the boss is defeated."
- **Apply:** Use for cooperative assistance.
- **Check:** Summons join the correct session, limits apply, and departure conditions work.
- **Distinguish:** Summoning invites help; [Player Invasion](interaction-and-exchange.md#player-invasion) brings opponents.
- **Related examples:** [Mixer #388](https://davidnorman.dev/game-mixer/cards/388.png).

### Voting

Collective decisions made by player votes, such as eliminating suspects.

- **Say this to an AI:** "Hold vote rounds where players vote to eject a suspect, and skip on ties."
- **Apply:** Use in social deduction games.
- **Check:** Votes are tallied correctly, ties follow rules, and results apply.
- **Distinguish:** Voting decides collectively; [Hidden Roles and Traitors](information-and-hidden-state.md#hidden-roles-and-traitors) create the suspicion.
- **Related examples:** [Mixer #375](https://davidnorman.dev/game-mixer/cards/375.png).

### Take-That

Actions that directly hinder opponents, such as attacks, steals, or setbacks.

- **Say this to an AI:** "Add items that target rivals, like homing attacks or steals, and balance them with defensive items."
- **Apply:** Use in party and competitive games.
- **Check:** Targeted effects apply to chosen opponents, and counters work.
- **Distinguish:** Take-That hinders opponents directly; [Player Invasion](interaction-and-exchange.md#player-invasion) enters an opponent's session.
- **Related examples:** [Mixer #399](https://davidnorman.dev/game-mixer/cards/399.png), [Mixer #400](https://davidnorman.dev/game-mixer/cards/400.png).
