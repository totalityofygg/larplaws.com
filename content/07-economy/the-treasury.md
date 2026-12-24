---
title: The Treasury
section: Economy
order: 1
status: draft
---

# The Treasury

The **Treasury** is the economy outside the game -- the whole LARP world's coin and goods. Merchants buy from it and sell to it, and its prices react to what players do.

Your **[Ledger](coin-and-the-bank.md#your-ledger)** is your character's share of the Treasury -- your inventory in the app containing every coin and every good you own.

## Buy and Sell prices

Every good has a **Buy** price (what the Treasury charges a Merchant) and a lower **Sell** price (what the Treasury pays). The gap between them is what keeps Merchants from simply flipping goods with the Treasury.  The real money is in dealing with players.

## Who sees what

- **Everyone** sees each good's **average price over the last 3 Sessions**, which is enough to know what to charge in a [Storefront](storefronts.md).
- **Merchants** see the Treasury's **current** prices, so they can spot something priced low and turn a profit.

## How prices move

Every good has a **base price**, set in [Prices](prices.md). Two things move it, and the Treasury **recalculates once per Session**, at the start,  so prices hold steady while everyone's trading.

### 1. The Treasury: every price at once

The **Treasury** holds all the coin that isn't in players' hands. Its **base** is all the coin the game has ever put in: **100 coins per player** when they join, plus each year's top-up.

- **Treasury below base** → players are holding more coin → **everything costs more**.
- **Treasury above base** → coin is scarce → **everything costs less**.

**For every 10% the Treasury is away from base, prices move 5%**, up to **±50%**.

*Example:* There are 30 players, so the base Treasury is 3,000 coins. Players start with almost nothing, so the Treasury sits at base and prices are normal. Gatherers sell to the Treasury and coin flows out: once players hold 1,000 coins of "stuff", the Treasury is now at 2,000 coins, which is a third below base, making prices about **17% higher** i.e. a 10-coin sword now costs 12. As players buy from the Treasury, coin flows back and prices ease.

Player count alone doesn't move prices: each new player brings both their 100 coins and their Actions, so the balance stays the same.

### 2. Cover: one good at a time

The app knows what's in every Ledger and in the Treasury's warehouse. It **doesn't** know what happens to a tag once it's out in the game, so it counts the difference: **anything withdrawn at check-in that isn't deposited at checkout is counted as used up**. Some of it is really in someone's pocket, or was traded or looted, and it simply reappears when someone deposits it. Over a few Sessions that evens out.

What matters isn't how much of a good there is, but how long it would **last**:

> **Cover = units held (Ledgers + warehouse) ÷ units used up per Session**

"Used up" is averaged over the last 3–4 Sessions, so one odd weekend doesn't swing prices.

- Target cover is **2 Sessions**.
- **For each Session above target, that good is 10% cheaper.** For each Session below, **10% dearer.** Up to **±50%**.

*Example:* players use about 30 Meals a Session, and 150 are around — 5 Sessions of cover, 3 over target. Meals are **30% cheaper**, a hint for Cooks to ease off for a while. Let cover fall to 1 Session and Meals are 10% dearer: a hint for someone to cook.

A new good with no history yet uses an estimate of 1 per player per Session (or whatever the Referee sets).

### Putting it together

> **Price = base price × Treasury effect × cover effect**, rounded to whole coins, minimum 1.

### Tracking tags

To count tags out in the world, **every tag carries a serial number** (or QR code). The app logs each one when it's issued at check-in and when it's deposited at checkout. Used and expired goods are thrown away, never turned in, so a tag that's withdrawn and doesn't come back is counted as **used up** until someone deposits it.

### When the Treasury runs dry

If the Treasury reaches **zero**, the Treasury has nothing to pay with: it **stops buying** until coin flows back in from Merchants buying. It's the Treasury's own bank run.

## When nobody plays a profession

The economy adapts to which vocations people play. If nobody plays a Cook, the Treasury's Meal stock runs out and the price climbs every Session, which is a signal for someone to take up cooking. The Treasury itself acts as the NPC vendor, so nobody starves, they just pay a premium.
