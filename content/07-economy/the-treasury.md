---
title: The Treasury
section: Economy
order: 1
status: draft
---

# The Treasury

>The **Treasury** is the economy outside the game -- the whole LARP world's coin and goods. Merchants buy from it and sell to it, and its prices react to what players do.

>Your **[Ledger](coin-and-the-bank.md#your-ledger)** is your character's inventory in the Guildhall, containing every coin and every good you own.

## Buy and Sell prices

Every good has a **Buy** price (what the Treasury charges) and a lower **Sell** price (what the Treasury pays). The gap between them is what keeps Merchants from simply flipping goods with the Treasury.  The real money is in dealing with players.

**Merchants get a trade discount:** they pay **10% less** than the Buy price. It's worked out last, after everything below, and rounded to whole coins.

## Who sees what

- **Everyone** sees each good's **average price over the last 3 Sessions**, which is enough to know what to charge in a [Storefront](storefronts.md).
- **Merchants** see the Treasury's **current** prices, so they can spot something priced low and turn a profit.

## How prices move

Every good has a **base price**, set in [Prices](prices.md). Two things move it, and the Treasury **recalculates once per Session**, at the start,  so prices hold steady while everyone's trading.

### 1. The Treasury: every price at once

The **Treasury** holds all the coin that isn't in players' hands. The game puts in **100 coins per player** when they join, plus each year's top-up. The Treasury's **base** is **80%** of all the coin that's still in the game: at base, players hold the other 20%, and prices are normal.

>[!info]
>**Treasury below base** → players are holding more coin → the Treasury **charges more and pays less**.
>
>**Treasury above base** → coin is scarce → the Treasury **charges less and pays more**.

**For every 10% the Treasury is away from base, prices move 5%**, up to **±50%**. Buy and Sell prices always move in **opposite directions**, so a Treasury that's short of coin draws it back in instead of paying it out faster.

>*Example:* There are 30 players, so the game has put in 3,000 coins, and the base is 2,400. Players start with almost nothing, so the Treasury holds nearly all 3,000. That's 25% above base, so a new game opens with prices about 12% cheaper than normal: a 10-coin sword costs 9. Gatherers sell to the Treasury and coin flows out. Once players hold 1,400 coins, the Treasury is down to 1,600, a third below base, so it charges about **17% more** and pays about **17% less**. A sword it normally sells for 10 coins now costs 12, and it pays 5 for one instead of 6. Crafters do better selling to other players, coin flows back as people buy from the Treasury, and prices ease.

**The Treasury only ever holds coin, never goods.** It isn't a shop with shelves: it trades with the world outside the game, so goods turn into coin the moment they reach it.

- **Goods the Referees give out** cost it their full [Value](prices.md), even the few things it never sells. That covers plot rewards, a [Patron's gift](../06-vocations/entertainer.md#find-patron) and [treasure](../08-running-a-game/the-guildhall.md#treasure-release) at an event. If it can't afford them, the Referee can't give them.
- **Goods that come back** pay it their full Value: whatever a Referee takes, leftover treasure, and everything a [retired](coin-and-the-bank.md#when-a-character-leaves) character owned.
- **Merchants** buy and sell at its Buy and Sell prices, and that's the only coin that moves.
- **Goods the State takes** pay it their full Value too: what's [seized](black-market.md#heat) in a raid, and Jewelry spent on a Bribe. Fines and seized coin go to it as they are.
- **ILLEGAL goods** aren't worth anything to it. It doesn't pay for them, and any that come back are destroyed.

So when Referees put goods into the game, coin leaves it. When goods come back, so does the coin.

>*Example:* the Treasury has 50 coins. I give a player a Meal worth 2 and some Leather worth 4. The Treasury has 44. If I take the Leather back, it has 48.

>*Example:* the Treasury has 2,400 coins out of 3,000, right at base. A Referee gives out 90 coins' worth of goods. Now there are 2,910 coins in the game, the base is 2,328, and the Treasury has 2,310. That's less than 1% below base, so prices hardly move.

Player count alone barely moves prices: each new player brings both their 100 coins and their Actions, so the balance stays about the same.

### 2. Cover: one good at a time

The Guildhall knows what's in every Ledger. It also knows what gets used there: materials that go into crafting, and Meals people eat. It **doesn't** know what happens to a tag once it's out in the game, so it counts the difference: **anything withdrawn at check-in, or put out as treasure, that isn't deposited at checkout is counted as used up**. Some of it is really in someone's pocket, or was traded or looted, and it simply reappears when someone deposits it. Over a few Sessions that evens out.

What matters isn't how much of a good there is, but how long it would **last**:

> **Cover = units held (in every Ledger) ÷ units used up per Session**

"Used up" is averaged over the last 4 Sessions, so one odd weekend doesn't swing prices.

- Target cover is **2 Sessions**.
- **For each Session above target, that good is 10% cheaper.** For each Session below, **10% dearer.** Up to **±50%**.

>*Example:* players use about 30 Meals a Session, and 150 are around -- 5 Sessions of cover, 3 over target. Meals are **30% cheaper**, a hint for Cooks to ease off for a while. Let cover fall to 1 Session and Meals are 10% dearer: a hint for someone to cook.

**If nobody has used a good lately,** the Guildhall guesses 1 per player per Session, and that can only make it cheaper. Having few of something doesn't make it dearer if nobody wants it. So in a new game, only the Treasury's coin moves prices.

### Putting it together

> **Price = base price × Treasury effect × cover effect**, rounded to whole coins, minimum 1.

Work it out once for the Buy price and once for the Sell price, starting from each one's base in [Prices](prices.md). The Treasury effect pushes them in opposite directions; cover moves both the same way.

**The Treasury never pays more for something than a Merchant pays for it.** Rounding could do that to a cheap good, so if it would, it pays the same.

### Tracking tags

To count tags out in the world, **every tag has its own QR code**, with a [shortcode](../00-playing-the-game/tags.md#whats-on-a-tag) under it. The Guildhall logs each one when it's issued at check-in, and when the Referees add it back to a Ledger after checkout. Used and expired goods are thrown away, never turned in, so a tag that's withdrawn and doesn't come back is counted as **used up** until someone deposits it.

>[!note] For Referees
>Enter the [checkout envelopes](../08-running-a-game/the-guildhall.md#checkout-envelopes) before you open the Guildhall. Until you do, everything people took to the event looks used up, so it's dearer. If you find one late, prices are worked out again, unless a Merchant has already traded with the Treasury. Then they're fixed for the Session.

### When the Treasury runs dry

If the Treasury reaches **zero**, the Treasury has nothing to pay with: it **stops buying** until coin flows back in from Merchants buying. It's the Treasury's own bank run.

## When nobody plays a profession

The economy adapts to which vocations people play. If nobody plays a Cook, Meals run short and the price climbs every Session, which is a signal for someone to take up cooking. The Treasury itself acts as the NPC vendor, so nobody starves, they just pay a premium.
