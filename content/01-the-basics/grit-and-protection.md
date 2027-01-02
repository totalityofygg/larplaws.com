---
title: Grit and Protection
section: The Basics
order: 7
status: draft
---

# Grit and Protection

How much punishment you can take comes in two pools:

- **Protection**:  from Armor or Ward. Lost **first**.
- **Grit**: your own toughness. Lost once Protection is gone.

## Grit

Every character starts with **2 Grit** and gains **+1 per level**, reaching 11 at level 10. The Talents **Hardy**, **Mighty** and **Indefatigable** add +2 each: Combat has all three, Guile has Hardy and Mighty, and Sorcery has Hardy.

When you're hit with no Protection left, you lose Grit equal to the damage. Healing restores Grit - and only Grit. It comes from the gods' **Purity**, or from a potion, salve or Doctor's **Vocation Heal**, which works whatever your Marks.

Various potions and spells can boost your Grit. You can only have one effect that boosts your Grit active at a time (see [Effects](effects.md#one-at-a-time)).  Hardy, Mighty and Indefatigable don't count toward this: they're part of you.

The amount of extra Grit you can have is never greater than +7.

## Protection

Protection is a **separate pool** of points, lost **before** Grit. It comes from **one place at a time**: **Armor** (worn), **Ward** (magic), or a **boost** someone gives you. Armor[2] or Ward[2] gives 2 Protection. **They never add together.**

### Armor

- An armor tag's number is both its **type** and the **Protection** it gives: Armor[4] (Chain) gives +4 Protection. Types 1–3 are **Light Armor**, made by Outfitters; 4–6 are **Heavy Armor**, made by Smiths.
- Protection **can't be healed - only repaired.** Anyone can repair their own armor during a [Breather](fights-and-breathers.md), up to 3 Protection. Going higher takes an [Armor Kit](#armor-kits).
- To wear armor you need the appropriate Talent - **Armor[2/4/6]** under [Combat](../03-talents/combat.md), or **Armor[1-3]** under [Guile](../03-talents/guile.md), which covers light Armor only. Armor[2] lets you wear Hides or Leather; Armor[4] adds Hardened Leather and Chain.  You also need the appropriate **tag** to indicate you own the appropriate Armor.  Finally, the costume you wear in game must reflect the kind of Armor you're wearing - identifiable at a glance from other players.

| Type | Armor            |
| ---- | ---------------- |
| 1    | Hides            |
| 2    | Leather          |
| 3    | Hardened Leather |
| 4    | Chain            |
| 5    | Half Plate       |
| 6    | Full Plate       |

Types 1-3 are light, non-metal armor. Metal starts at 4.

### Armor Kits

On your own, a Breather repairs your armor only up to **3 Protection**. That's all of it if you wear Light Armor. **Heavy Armor needs an Armor Kit** to get back to full:

| During a Breather, with... | Repairs your armor up to |
| --- | --- |
| No kit | 3 Protection |
| **Armor Kit[1]** | 4 Protection |
| **Armor Kit[2]** | 5 Protection |
| **Armor Kit[3]** | 6 Protection |

- **You can only use a kit during a Breather**, and it never takes your armor above its own number.
- **A kit doesn't run out.** Use it every Breather, for as long as it lasts. It wears out after **4 events** (see [Shelf life](../07-economy/goods.md#shelf-life)).
- **One kit works on one person at a time**, for the whole Breather.

> **Example:** You're wearing Armor[6], and a fight leaves you with 1 Protection. Take a Breather and you're back to 3. Take it with an Armor Kit[3] and you're back to 6. 

### Ward

Mages can't cast spells in armor. Instead they buy **Ward[1-3]** (Sorcery Talents), which gives that much Protection, restored by magic during a Breather.

### Other Protection

Spells and gifts that put something *between you and the blow* add to **Protection**, not Grit. They're called as **Protection 1 / 2 / 3**: the *Stone Hide* spell is "Magic Protection 2", adding 2 to your Protection.

Extra Protection like this:

- **doesn't stack with Armor or Ward.** Your Protection comes from one place. If you're wearing Armor and someone casts Stone Hide on you, **choose which counts** until your next Breather: your Armor, or the boost. Only one boost at a time, too - see [Effects](effects.md#one-at-a-time);
- is **gone once it's used** - a Breather doesn't repair it;
- **ends when you take a Breather**, if you haven't used it up already.

## How tough can you get?

At level 10:

| Build | Grit | Protection | Total |
|---|---|---|---|
| Mage | 13 (11 + Hardy) | Ward[3] | 16 |
| Rogue | 15 (11 + Hardy, Mighty) | Armor[3] | 18 |
| Fighter | 17 (11 + Hardy, Mighty, Indefatigable) | Armor[6] | 23 |

**The ceiling.** No Hero has more than **17 Grit** and **6 Protection** of their own. A Potion of Fortitude[7] (for example) could add **+7 Grit** on top, so **30 is the most any Hero can have**.

## Damage scale

| Hit | What it means                                                   |
| --- | --------------------------------------------------------------- |
| 1   | Every ordinary weapon hit                                       |
| 2   | A skilled strike                                                |
| 3   | A strong strike                                                 |
| 5   | A mighty blow or a fireball                                     |
| 10  | A colossal, once-only blow - legendary, not generally available |


## Going down

When your Grit goes to 0, you are down and bleeding. Depending on your current Grit, your character will have a specific Trait:

| Trait             | Grit    | What it means                                                     |
| ----------------- | ------- | ----------------------------------------------------------------- |
| **Alive**         | Above 0 | Conscious and acting normally                                     |
| **Incapacitated** | Any     | You're out, and defenseless                                       |
| **Bleeding**      | 0       | Down and dying. Count to 100: if nobody aids you by then, you die |
| **Dead**          | —       | [Fate](../05-fate/index.md) takes over                            |

**You can't go below 0 Grit.** Extra damage past 0 is lost; it doesn't make you any more dead.

### Aid

Either of these stops the Bleeding count:

- **Healing:** you go up to that many Grit. "Purity 2" or a salve's "Vocation Heal 2" on someone Bleeding puts them at 2 Grit.
- **Remedy Bleeding** (a Bandage, for example): you go up to **1 Grit**. It only works on someone who is Bleeding. A Doctor can do this without a Bandage, but it leaves you Knocked Out: see [Stabilize](../06-vocations/doctor.md#in-game).

## Incapacitated

**Incapacitated** is a Trait that means you can't take any actions at all. Several effects and states give it:

- **Knockout**
- **Bleeding**
- **Paralyze**

Because it's a Trait, calls and items can target it: "only works on characters who are Incapacitated". For example, you can't give a potion to someone who is Incapacitated: only magic, or something a Doctor makes (a Bandage, a Salve or Smelling Salts), can help them.

Someone can also drag you out of a fight, without touching you: see [Moving someone](../00-playing-the-game/player-safety.md#moving-someone).

## The Death Blow

Incapacitated characters don't die from more hits. To finish one off, you need a **Death Blow**:

1. Touch your **weapon** to them.
2. Count slowly in a loud voice to **five**: "**One… two… three… four… five…**"
3. Say "**Might Death**".

- Only a **weapon** can deliver a Death Blow - not a packet or a spell (though certain Legend abilities may allow this).
- Anyone nearby can hear the count, so allies have five seconds to stop you.
- **It can be Resisted.** Resists work even while you're Incapacitated: "Resist Might" or "Resist Death" stops it.
- **Sleep:** a Death Blow wakes a sleeping target the moment the attacker says "One".
- **Skipping the count:** an [Assassin's Poison](../06-vocations/spy.md#making-poison) lets you skip it once - touch a coated weapon to them and say "Blight Death". A rare weapon may carry **Executioner**, which does the same every time; no character can learn it.