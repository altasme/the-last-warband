# HANDOFF → Lead Game Design

**From:** Lead Game Engineer · **Project:** The Last Warband (working title, D-01) · **Handoff v1 · 2026-12-11**

> **v1 changes (director decisions, authoritative; spec is now v2.1):** Q-ENG-01 is resolved as company morale only (spec 7.0a, D-08 and D-23). Q-ENG-02 is resolved as a male-only combat roster (D-21). Art filenames carry no version suffix (D-22). These supersede anything in v0.
> **v1.1 (2026-12-11, art addendum added by Lead Art at the director's request; engineering's text is unchanged):** new **§10 Notes from Art**. It covers the approved art direction, what art needs in the DES-1b visual briefs, the proposed art ids for the DES-1 items, and the equipment rules that design data must respect. The DES-1b row in §5 points to it.
>
> **v1.3 (2026-12-15, art update by Lead Art; engineering's text is still unchanged):** §10.3 now matches art's asset manifest. Each art id shows which **brief section** it waits on. Icon names are given for the blocked items, and the bandit clothing and head cover ids are added. The 7 Castilian items are marked **pending your Castilian check**. New §10.6 covers the colour presets and the Sigbin parts. Art's live status is `documentation/art/asset_manifest.md`.
>
> **v1.2 (2026-12-15, art update by Lead Art; engineering's text is still unchanged):** §10 updated with what art has delivered since. The **Castilian Arquebusier** is done, as are **item icons for the whole Castilian kit**. Every equippable item now has **two art assets** (worn layer + icon, new §10.5). There are two heads for `head_pool`, and every art id in §10.3 now carries its status. **Art is still blocked on DES-1b** for the Tagalog, Bandit and Sigbin units.
**Spec of record:** *THE LAST WAR BAND — Master GDD & Technical Build Spec v2* (repo: `documentation/spec/THE_LAST_WAR_BAND_spec_v2.md`). Section numbers below (§x) refer to it.

> You're in a separate chat and may not see the repo. This document is written to stand alone. Paste it into your chat with the spec.

---

## 0. TL;DR

1. Engineering starts **Phase 0 (foundation)** and **Phase 0.5 (mechanics research)** now, then **Phase 1 (hex combat prototype)**.
2. The first thing that blocks engineering on your side is the **Phase 1 Combat Content Pack** (§5, item **DES-1**): 8 weapons with skills, 4 armors, 2 shields, 3 enemy templates, and the status-effect list. Placeholder quality is fine (`PH_` names), but the numbers must be real enough to simulate.
3. The second is **answers to the remaining open questions in §3**. Q-ENG-01 and Q-ENG-02 are now decided by the director.
4. Deliver content as **JSON** in the templates in §6 (ENG-01). Engineering converts it to Godot resources. You never touch engine files.
5. You own **what** exists, what it's called, its numbers and text, and its historical grounding. Engineering owns **how rules work**. Art owns **how it looks**.

---

## 1. Your remit

**You own**
- Content definitions and their values: weapons, armor, backgrounds, traits, perks, injuries, enemies, parties, loot, events, contracts, ambitions, origins, settlements, trade goods.
- All player-facing names and text (English at 1.0; D-18).
- Setting research and citations in `data/_sources.md` (§3.1 rule 2). **Every final (non-`PH_`) faction, unit or item concept needs at least one source.**
- **Balance targets** that engineering's headless simulator tests against (§5, DES-6).
- **Visual briefs** for art: what each faction, unit and creature *is* and must communicate (art decides how it looks).
- Recommendations to the director on the open Appendix A decisions that touch design (D-01, D-07, D-11, D-13, D-16, D-17, D-20).

**Engineering owns (don't redefine; ask instead)**
- Rule formulas and core constants: AP per turn, hit-chance clamps, head-hit base, surround bonus, fatigue recovery, morale checks, XP split and so on. These are researched and tagged VERIFIED or PROPOSED in `mechanics_reference.md` (§XXIX-B). You'll get that document and can challenge any PROPOSED value.
- Schemas, ids, effect and condition vocabularies, the AI architecture, saves.

**Hard guardrails (from the spec; violations get bounced)**
- **No new systems** (§1.2, Rule 11). If design needs a mechanic that the vocabulary in §7 can't express, file a CR (format in §9). Don't invent rules inside text or numbers.
- **No Battle Brothers names** in any player-facing text, including BB creature names (§1.3, D-19). Use the LWB terms (§2.1).
- **Cultural integrity (§3.1):** no interchangeable cultures; no real ethnic group as a hostile *category*; no faith as the "evil side"; babaylan are a background or event figure, never an enemy faction; *alipin* is handled with care. Flag anything uncertain with `[VERIFY]` rather than inventing history (Rule 13).
- **Placeholders** have display names that start with `PH_` (e.g. `"name": "PH_Bamboo Spear"`). Ids never carry `PH_` and never change.
- **Equipment is the dominant progression lever** (§XV). Character scaling must not make gear irrelevant.

---

## 2. Engineering schedule (what you're feeding)

| Phase | Engineering builds | Needs from design (by phase start) |
|---|---|---|
| 0 Foundation | Project, Registry, saves, CI, JSON→`.tres` importer | Nothing blocking. DES-0 answers help. |
| 0.5 Mechanics research | `mechanics_reference.md` (BB rules tagged VERIFIED/PROPOSED) | Nothing. You *review* it when it ships. |
| **1 Hex combat** | Hex grid, AttackResolver, AI, suspend, placeholder paper-doll | **DES-1 Combat Content Pack**, **DES-0 answers** |
| 2 Characters & equipment | Warriors, backgrounds, traits, perks, injuries, Fallen, inventory, named items | **DES-2** |
| 3 Company | Roster, formation, wages, provisions, ledger, ambitions | **DES-3** |
| 4 Overworld | Island worldgen, roads, ports, travel, parties | **DES-4** |
| 5 Settlements & contracts | Markets, conditions, contracts, negotiation, renown | **DES-5** |
| MVP gate (§25.1) | 30-day campaign on a phone | DES-6 balance targets, DES-7 event set |

The MVP scope is fixed by §25.1: **one island; Castilian Expedition + Tagalog polity; Bandits; Sigbin; ~25 items; 10 backgrounds; ~20 perks; 6 contract types; 30 events; 1 origin; no crisis.** Design for that first. Content for the other factions and hostiles is **post-MVP-gate** and shouldn't take your time yet, beyond research.

---

## 3. Open questions engineering needs answered (DES-0)

Bring your recommendation; the director decides. Each one notes what it blocks.

**Q-ENG-01: Mood vs. desertion. ✅ DECIDED by the director (spec 7.0a, D-08).**
Individual mood stays deferred. There is **one company morale value**: unpaid wages and empty provisions lower it, prolonged hardship raises desertion risk, restored pay and food let it recover, and ambitions boost it. Desertion removes the warrior from the roster. **Don't design** per-warrior moods, daily mood events or happiness calculations.
*What design still owes (DES-3):* company morale tier names and cut-offs, the starting value, daily fall and recovery rates, the ambition boost size, the hardship threshold (days), desertion chance by tier and duration, and optional trait or background weights for who deserts.
*Still open (D-23, director):* what company morale does in combat. Engineering recommends that the tier sets warriors' starting combat morale state. Give a recommendation.

**Q-ENG-02: Combat roster sex. ✅ DECIDED by the director (D-21): male warriors only.**
All recruitable backgrounds, *babaylan* included, produce male warriors. Write background text and sources to fit. There are no gender-based stat modifiers. Female characters may appear in **non-combat** roles (events, settlement characters, contract givers) where the setting supports it. Name lists (Q-ENG-06) for recruits are male names. Female names are needed only for event and non-combat characters.

**Q-ENG-03: Arquebus reload model.** *(blocks DES-1)* §4.4 allows "multi-turn or high AP". Engineering recommends the BB approach: `shoot` empties the weapon, and a separate `reload` skill (AP cost set by you) reloads it. The loaded state is saved on the item instance. Confirm, or choose otherwise.

**Q-ENG-04: Throwing-weapon ammo.** *(DES-1)* BB-style throwing weapons have a small stack of uses per battle. Confirm that model and give per-item counts. Are thrown spears recoverable after battle?

**Q-ENG-05: Currency name (D-16)** and **renown tier names** (§XVI, original names). *(Phase 3 and 5; UI strings)*

**Q-ENG-06: Name generation.** *(Phase 2)* The `names` RNG stream needs **culturally grounded name lists** for each recruit origin (Tagalog, Visayan, highland, southern, Castilian, Chinese) and for epithets/nicknames. Sources required. Recommend whether names should match a warrior's background or recruit settlement.

**Q-ENG-07: Faction self-names (D-11).** For MVP: in-world names for the Tagalog polity and the Castilian Expedition (and the Castilian-perspective exonyms for dialogue only). Use `PH_` until researched.

**Q-ENG-08: Difficulty axes (D-17).** Which economy and combat knobs exist, with values per difficulty level (e.g. `wage_mult_pct`, `enemy_budget_mult_pct`). Engineering only exposes knobs you list.

**Q-ENG-09: Hidden recruit info.** §7.7 allows BB-style hidden stats and a "try-out" fee. Define exactly what is visible before and after a try-out, and the fee formula.

---

## 4. Spec issues found by engineering (FYI; please sanity-check)

| # | Issue | Engineering default |
|---|---|---|
| 1 | §20.3 naming said `_vNN`, but its own example had none | **Resolved:** no version suffix (D-22, spec v2.1) |
| 2 | D-15 covers two unrelated topics (device floor and food types) | Treat as D-15a (device) and D-15b (food) |
| 3 | §25.1 asks for ~25 items, while Phase 1 has 8 weapons, 4 armors and 2 shields | Phase 1 is a subset of the MVP 25 |
| 4 | §4.2 "Archer [VERIFY]" (Tagalog) and §5.1 bandit "Archer/Slinger [VERIFY]" | Use `PH_` until research confirms; thrown spears are the safe default ranged option |
| 5 | Ambition "morale boost" needed a system that D-08 defers | **Resolved:** company morale (spec 7.0a). Combat effect still open (D-23) |

---

## 5. Deliverables, in priority order

| ID | Deliverable | Due (engineering phase start) | Notes |
|---|---|---|---|
| **DES-0** | Answers to Q-ENG-03…09 (recommendations) and a recommendation on D-23 | **ASAP** | Q-ENG-01 and Q-ENG-02 are decided |
| **DES-1** | **Phase 1 Combat Content Pack** | **Phase 1** | See 5.1. `PH_` names are OK |
| DES-1b | Visual briefs for art: Castilian Expedition, Tagalog polity, Bandits, Sigbin (1 page each) | **Now: art is waiting on Tagalog, Bandits and Sigbin** | What it is, rank cues, what's distinctive, sources, and what to avoid. **Art's template: §10.2** |
| DES-2 | 10 backgrounds, ~20 traits, ~20 perks (tree with tiers), temporary-injury table by damage type, permanent injuries, ~5 named-item templates, name lists | Phase 2 | Perks must use the vocabulary in §7 |
| DES-3 | Origin "Remnants" (D-07), ~12 ambitions, wages and provisions tuning, **company morale and desertion data** (spec 7.0a) | Phase 3 | Company-level only; no per-warrior mood |
| DES-4 | MVP island design brief: biomes present, settlement count/types/sizes, faction split, trade goods, Sigbin and bandit spawn rules, sea-event pool (D-20) | Phase 4 | Worldgen is procedural; you give rules and weights, not a hand map |
| DES-5 | 6 contract types as state machines; market weights; settlement conditions; renown tiers; negotiation rules | Phase 5 | |
| DES-6 | **Balance targets** for the simulator | Phase 1 (combat) → Phase 3 (economy) | See 5.2 |
| DES-7 | 30 events (MVP) | Phase 5 | Mixed contexts; at least 5 role-bound (character) events |
| DES-R | `data/_sources.md` entries for every non-`PH_` concept | Continuous | Appendix B setting list |

### 5.1 DES-1: Phase 1 Combat Content Pack (most urgent)

The pack's purpose is to **exercise every combat rule in the Phase 1 test plan**. Pick names and history as you see fit, but the set MUST cover:

**Weapons (8):**
- 1H blade (cut)
- 1H blunt (dazes; good vs armor)
- 1H spear (thrust + spearwall)
- 2H heavy blade (arc/swing attack + single heavy strike), e.g. kampilan
- reach polearm or pike (attacks at range 2)
- bow (ranged, ammo)
- throwing spear (thrown, limited uses)
- arquebus (shoot + reload; high armor damage; poor long-range accuracy; morale effect)

**Armor (4):** light body, heavy metal body, light head, metal head. They must show the fatigue-penalty trade-off.

**Shields (2):** a small buckler (rodela-style) and a large shield (tall or long). At least one uses `shieldwall` and one uses `knock_back`.

**Enemy templates (3):** a weak bandit (Thug), a bandit ranged unit (`PH_` until VERIFY), and a Castilian armored unit (Rodelero or Arquebusier), all built only from the items above.

**Status effects:** the Phase 1 list in §9.16 (bleeding, dazed, stunned, knocked back, disarmed, the morale states, night penalty). For each: duration, stacking, and per-turn effect values.

**Temporary injuries:** at least 2 per damage type (cut, pierce, blunt). Phase 1 needs only temporary injuries.

Use the skill behaviours in §7.3. If a weapon needs a behaviour that isn't listed, file a CR instead of improvising.

### 5.2 DES-6: Balance targets

Engineering's simulator (§26.3) runs N battles per matchup and reports win rate, average turns, damage share by weapon, and stalls. Give targets as testable lines, for example:

```
BT-01  6x Remnants veterans (starting gear)  vs  6x bandit Thug     → player win 85–95%, avg 6–10 rounds
BT-02  6x Remnants veterans                  vs  4x Castilian Rodelero → player win 35–55%
BT-03  Arquebus damage share in mixed fights ≤ 30%
BT-04  Day-30 company (typical)              vs  Sigbin pack (5)    → win 50–70%, ≥1 serious injury in 60%
```

Engineering logs violations in `known_issues.md` and reports them back to you.

---

## 6. Data format (ENG-01 … ENG-04)

General rules:
- One JSON **file per type, containing an array** (e.g. `data_src/weapons/phase1_weapons.json`). Fine to split by faction or set.
- `id`: `<type>.<snake_case>`, permanent. Display `name` starts with `PH_` while it's a placeholder.
- Percentages are whole-number integers with a `_pct` suffix. Every other number is an integer (HP, armor, AP, fatigue, gold, days).
- References use ids (`"skills": ["skill.thrust"]`).
- `art`: an **art id** from the art lead's manifest. Leave it `null` if not yet assigned; engineering assigns placeholders.
- `sources`: keys into `_sources.md` (e.g. `["scott1994_barangay_p142"]`). It may be empty only on `PH_` content.
- `notes`: free text for engineering or art. It's ignored by the game.
- **Schema v0 is provisional.** The canonical schema will be `documentation/data_schema.md` (Phase 0 deliverable C). If field names change, engineering migrates your files; you won't need to redo them.

If your chat can't write files, put each file in a fenced block headed with its target path:

````
`data_src/weapons/phase1_weapons.json`
```json
[ ... ]
```
````

### 6.1 Weapon + skills

```json
[
  {
    "id": "weapon.bamboo_spear",
    "name": "PH_Bamboo Spear",
    "desc": "A fire-hardened spear. Cheap, light, keeps foes at bay.",
    "family": "spear",
    "hands": 1,
    "damage_min": 25, "damage_max": 30,
    "armor_damage_pct": 90,
    "armor_ignore_pct": 25,
    "hit_mod_pct": 20,
    "range": 1,
    "reach": false,
    "skills": ["skill.thrust", "skill.spearwall"],
    "ammo": null,
    "fatigue_penalty": 0,
    "durability": 48,
    "value": 180,
    "tier": 1,
    "faction_pools": ["faction.tagalog", "faction.bandits"],
    "art": "weapon_spear_bamboo_01",
    "sources": [],
    "notes": "Numbers are placeholders pending mechanics_reference."
  }
]
```

```json
[
  {
    "id": "skill.thrust",
    "name": "Thrust",
    "desc": "A quick, accurate thrust.",
    "behaviour": "attack_single",
    "ap": 4, "fatigue": 10,
    "range_min": 1, "range_max": 1,
    "hit_mod_pct": 0,
    "damage_mult_pct": 100,
    "head_hit_mod_pct": 0,
    "applies": [ { "status": "status.bleeding", "chance_pct": 0 } ],
    "damage_type": "pierce",
    "icon": "icon_skill_thrust",
    "notes": ""
  }
]
```

### 6.2 Armor & shield

```json
[
  { "id": "armor.padded_vest", "name": "PH_Padded Vest", "slot": "body",
    "armor": 60, "durability": 60, "fatigue_penalty": 6, "initiative_penalty": 0,
    "value": 150, "tier": 1, "faction_pools": ["faction.tagalog"], "art": null, "sources": [] },
  { "id": "shield.rodela", "name": "PH_Rodela", "slot": "off_hand",
    "melee_def": 15, "ranged_def": 15, "durability": 24, "fatigue_penalty": 4,
    "skills": ["skill.knock_back"], "value": 200, "art": null, "sources": [] }
]
```

### 6.3 Status effect & injury

```json
[
  { "id": "status.bleeding", "name": "Bleeding", "duration_turns": 2,
    "stacking": "stack",                   "max_stacks": 5,
    "tick": [ { "type": "hp_loss", "value": 5, "per": "stack" } ],
    "modifiers": [], "removed_by": ["skill.bandage"], "icon": "icon_status_bleeding" },
  { "id": "injury.cut_arm", "name": "Cut Arm", "kind": "temporary", "damage_type": "cut",
    "location": "body", "threshold_pct": 25,
    "modifiers": [ { "type": "stat_pct", "stat": "melee_skill", "value": -20 } ],
    "heal_days_min": 3, "heal_days_max": 5, "icon": "icon_injury_cut_arm" }
]
```
`stacking` is one of `refresh` | `stack` | `ignore`. `threshold_pct` is damage taken as a percentage of current HP. The exact rule is pending in mechanics_reference.

### 6.4 Enemy template, party template, loot table

```json
[
  { "id": "enemy.bandit_thug", "name": "PH_Thug", "faction": "faction.bandits",
    "attributes": { "hitpoints": 55, "fatigue": 90, "resolve": 40, "initiative": 100,
                    "melee_skill": 50, "ranged_skill": 30, "melee_defense": 0, "ranged_defense": 0 },
    "equipment": { "main_hand": ["weapon.bolo:60", "weapon.club:40"],
                   "off_hand": ["shield.ph_wicker:50", "none:50"],
                   "body": ["armor.padded_vest:70", "none:30"],
                   "head": ["none:80", "armor.headwrap:20"] },
    "perks": [], "traits": [], "ai_profile": "ai.opportunist",
    "xp_value": 100, "loot_table": "loot.bandit_common",
    "art": { "body": "body_male_01", "head_pool": "heads_mixed", "tint": "bandits" } }
]
```
Equipment entries are `"<id>:<weight>"`, rolled per slot through the `loot` RNG stream.

```json
[
  { "id": "party.bandit_raiders_small", "faction": "faction.bandits",
    "budget_min": 200, "budget_max": 450,
    "units": [ { "enemy": "enemy.bandit_thug", "cost": 50, "min": 2, "max": 8 },
               { "enemy": "enemy.bandit_ranged", "cost": 70, "min": 0, "max": 3 } ],
    "spawn": { "biomes": ["biome.lowland_forest", "biome.grassland"], "day_min": 1, "day_max": null,
               "crisis": null, "near": "roads" },
    "behaviour": "roam_ambush", "flee_below_strength_pct": 40,
    "encounter_text": "Ragged figures step from the cogon, blades out." }
]
```

```json
[ { "id": "loot.bandit_common", "rolls": 2,
    "entries": [ { "item": "item.trade_salt", "weight": 30, "qty_min": 1, "qty_max": 2 },
                 { "gold_min": 20, "gold_max": 80, "weight": 50 },
                 { "nothing": true, "weight": 20 } ] } ]
```

### 6.5 Background, trait, perk

```json
[
  { "id": "background.fisher", "name": "Fisher",
    "desc": "Spent a life on the water; tough hands, steady nerve.",
    "attribute_mods": { "hitpoints": [0, 5], "resolve": [0, 5], "melee_skill": [-5, 0] },
    "hire_cost": 90, "wage": 8,
    "starting_gear": { "main_hand": ["weapon.fishing_spear:70", "weapon.bolo:30"] },
    "trait_weights": { "trait.iron_lungs": 3, "trait.fearless": 1 },
    "excluded_traits": ["trait.fear_of_water"],
    "recruit_in": ["settlement_type.fishing_village", "settlement_type.coastal_village"],
    "names": "names.tagalog", "sources": [] }
]
```
`attribute_mods` values are `[min, max]`, rolled at generation.

```json
[
  { "id": "trait.iron_lungs", "name": "Iron Lungs", "polarity": "positive",
    "desc": "Recovers breath quickly.",
    "effects": [ { "type": "fatigue_recovery_add", "value": 3 } ] },

  { "id": "perk.shield_expert", "name": "Shield Expert", "tier": 2,
    "requires": [], "desc": "Shield defense +25%, shield damage taken -50%.",
    "effects": [ { "type": "shield_def_pct", "value": 25 },
                 { "type": "shield_damage_taken_pct", "value": -50 } ],
    "icon": "icon_perk_shield_expert" }
]
```

### 6.6 Event

```json
[
  { "id": "event.babaylan_tends_wounds",
    "context": "camp",
    "conditions": [ { "type": "has_background", "value": "background.babaylan" },
                    { "type": "any_warrior_injured" } ],
    "roles": { "healer": { "background": "background.babaylan" },
               "patient": { "injured": true } },
    "weight": 10, "cooldown_days": 30,
    "title": "Smoke and Leaves",
    "text": "{healer.name} burns a bundle of leaves over {patient.name}'s wound and murmurs...",
    "choices": [
      { "text": "Let them work.",
        "effects": [ { "type": "warrior_heal_injury", "role": "patient", "days": 3 } ],
        "result_text": "By morning the swelling is down." },
      { "text": "We have no time for this.",
        "effects": [] }
    ],
    "sources": [] }
]
```
Text placeholders: `{role.name}`, `{company.name}`, `{settlement.name}`, `{faction.name}`, `{gold}`. Contexts: `travel`, `settlement`, `camp`, `post_battle`, `recruitment`, `contract`, `location`, `sea_voyage`.

### 6.7 Contract (state machine)

```json
[
  { "id": "contract.hunt_bandits", "name": "Bandit Trouble",
    "givers": ["settlement_type.village", "settlement_type.fortified_town"],
    "conditions": [ { "type": "hostile_party_near", "faction": "faction.bandits", "radius_days": 3 } ],
    "pay_base": 400, "pay_per_difficulty_pct": 40, "time_limit_days": 10,
    "negotiation": { "advance_max_pct": 50, "patience": 3 },
    "steps": [
      { "id": "find", "objective": "reach_party", "target": "spawned:bandit_camp",
        "spawn": { "party": "party.bandit_raiders_small", "within_days": 2 },
        "text": "Find the bandits terrorising {settlement.name}.",
        "on_success": "return", "on_fail": "fail" },
      { "id": "return", "objective": "return_to_giver", "text": "Return for your pay.",
        "twists": [ { "chance_pct": 15, "goto": "ambush_on_return" } ],
        "on_success": "complete" },
      { "id": "ambush_on_return", "objective": "win_battle",
        "spawn": { "party": "party.bandit_raiders_small", "where": "on_path" },
        "on_success": "return", "on_fail": "fail" }
    ],
    "rewards": { "renown": 20, "relation": [ { "faction": "giver", "value": 5 } ] },
    "fail": { "renown": -10, "relation": [ { "faction": "giver", "value": -10 } ] } }
]
```

### 6.8 Ambition & origin

```json
[ { "id": "ambition.twelve_warriors", "name": "A Proper War Band",
    "desc": "Have 12 warriors in the company.",
    "available_if": [ { "type": "roster_size_lt", "value": 12 } ],
    "complete_if": [ { "type": "roster_size_gte", "value": 12 } ],
    "rewards": [ { "type": "renown_add", "value": 50 },
                 { "type": "company_morale_add", "value": 15 } ] } ]
```

```json
[ { "id": "origin.remnants", "name": "Remnants",
    "desc": "What is left of a broken company, owing money to the wrong people.",
    "gold": 600, "debt": { "amount": 1000, "due_day": 60, "creditor": "PH_" },
    "roster": [ { "background": "background.deserter", "level": 3, "gear": "kit.remnant_spear" } ],
    "stash": [ { "item": "item.provisions_rice", "qty": 20 } ],
    "modifiers": [], "start_region": "any_port", "sources": [] } ]
```

---

## 7. Vocabularies (what engineering will implement)

These are the building blocks your content may use. **Anything else needs a CR.** Engineering adds new entries when there's a real content need; that's normal and cheap, but it has to be explicit.

### 7.1 Stat ids
`hitpoints`, `fatigue`, `resolve`, `initiative`, `melee_skill`, `ranged_skill`, `melee_defense`, `ranged_defense`.

### 7.2 Effect types (traits, perks, injuries, status effects, backgrounds, named items)

| Type | Params | Meaning |
|---|---|---|
| `stat_add` | stat, value | Flat change to an attribute |
| `stat_pct` | stat, value | Percent change to an attribute |
| `hit_chance_add` | value, when? | Percentage points to own hit chance |
| `defense_hit_chance_add` | value, when? | Percentage points to enemies' hit chance against self |
| `damage_pct` | value, when? | Percent change to HP damage dealt |
| `armor_damage_pct` | value, when? | Percent change to armor damage dealt |
| `damage_taken_pct` | value, when? | Percent change to damage received |
| `head_hit_add` | value | Percentage points to head-hit chance |
| `ap_cost_add` | value, skill_tag? | AP cost change |
| `fatigue_cost_pct` | value, skill_tag? | Fatigue cost change |
| `fatigue_recovery_add` | value | Fatigue recovered per turn |
| `shield_def_pct` / `shield_damage_taken_pct` | value | Shield modifiers |
| `surround_bonus_add` | value | Changes surround bonus given or received |
| `morale_check_add` | value, context? | Resolve bonus on morale checks (`fear`, `ally_death`, …) |
| `immunity` | status | Can't receive that status |
| `grant_skill` | skill | Adds a skill |
| `hp_loss` | value, per? | Damage per tick (status effects) |
| `wage_pct` / `xp_gain_pct` | value | Company-side modifiers |
| `hook` | hook id, params | **Named special rule implemented in code**, e.g. `hook.refund_ap_on_kill`. Describe the hook in `notes`; engineering builds it |

### 7.3 Skill behaviours (Phase 1)

`attack_single`, `attack_arc3` (three adjacent hexes), `attack_reach2` (pike or polearm at range 2), `shoot` (ranged, ammo), `throw` (ranged, limited uses), `shoot_firearm` (empties the weapon), `reload`, `spearwall` (ZoC free attacks that stop movement), `shieldwall` (defense up until next turn), `knock_back`, `bandage`, `swap_weapon` (bag slot), `recover` (regain fatigue), `wait`, `defend`.

### 7.4 Conditions (`when`, event `conditions`, ambitions, contracts)

**Combat:** `target_adjacent_allies_gte`, `self_adjacent_enemies_gte`, `self_hp_pct_lte`, `target_hp_pct_lte`, `weapon_family`, `skill_tag`, `is_night`, `height_advantage`, `target_type` (`human`, `beast`, `armored`), `first_attack_this_turn`.

**Campaign:** `has_background`, `has_trait`, `any_warrior_injured`, `roster_size_gte` / `roster_size_lt`, `gold_gte` / `gold_lt`, `day_gte`, `in_biome`, `in_settlement_type`, `faction_relation_gte` / `faction_relation_lt`, `renown_gte`, `flag_set` / `flag_unset`, `hostile_party_near`, `company_morale_gte` / `company_morale_lt`.

### 7.5 Campaign effect types (events, contracts, ambitions)
`gold_add`, `provisions_add`, `item_give`, `item_take`, `warrior_add` (background, level), `warrior_remove` (`desert` / `die` / `leave`), `warrior_trait_add` / `warrior_trait_remove`, `warrior_injury_add`, `warrior_heal_injury`, `warrior_xp_add`, `warrior_hp_add`, `relation_add`, `renown_add`, `flag_set`, `start_combat` (party), `chain_event`, `offer_contract`, `company_morale_add` (company-wide only; spec 7.0a).

---

## 8. What engineering will send you, and when

| When | What |
|---|---|
| End of Phase 0 | `data_schema.md` (canonical schema v1); a validator you can run on JSON, or the director runs it; this handoff updated to v1 |
| End of Phase 0.5 | `mechanics_reference.md`: every core rule and constant tagged VERIFIED (with source) or PROPOSED. **Please review the PROPOSED values.** |
| During Phase 1 | Simulator reports against your DES-6 balance targets; a validation report on your DES-1 data |
| Every phase end | `implementation_status.md` (including what's *not* done) and an Android build for the director |

---

## 9. Handing back

**Format:** one response per deliverable ID, laid out like this:

```
## DES-1 — Phase 1 Combat Content Pack
### Summary (what's in it, what's PH_, what's VERIFY)
### Files
`data_src/weapons/phase1_weapons.json`  ```json …```
`data_src/skills/phase1_skills.json`    ```json …```
…
### Sources added to data/_sources.md   ```md …```
### Change Requests / Questions          CR-DES-01 …
### Notes for Art                        (visual intent per item, if any)
```

**Checklist before you send**
- [ ] Every id is `<type>.<snake_case>` and unique; every reference points at an id that exists (or is marked `NEW:`)
- [ ] Every percentage is an integer `_pct` field; there are no floats
- [ ] Placeholders say `PH_`; final content has `sources`
- [ ] No Battle Brothers names in any text
- [ ] Only vocabulary from §7, or a CR is filed
- [ ] You've listed what's *not* done or still uncertain

CR format:
```
CR-DES-<nn>
Area:      <spec section / file>
Ask:       <one sentence>
Why:       <what's blocked>
Proposal:  <suggested answer>
Blocking?: yes (which deliverable) / no
```

---

## 10. Notes from Art (v1.1, updated v1.2 on 2026-12-15, by Lead Art)

### 10.1 Approved art direction (director, 2026-12-11)
- **The style:** hand-painted 2D characters in the established modular paper-doll style of hex-tactics games. Compact proportions, large expressive heads, distinctive silhouettes, muted earthy colours and painterly textures. Every helmet, armor, weapon and shield is individually illustrated and visibly changes the character.
- **Battle Brothers is a reference only:** nothing is copied, traced or used as input.
- **The full guide** is `documentation/art/style_guide.md`.
- **Already done (all `wip` until the director signs off CR-ART-01):**
  - **Base:** the shared base male body, and two heads (`head_01`, `head_02`) with shared hair and beard.
  - **Castilian Rodelero kit:** morion, peascod breastplate, rodela, espada.
  - **Castilian Arquebusier kit:** buff coat, cabasset, arquebus.
  - **Item icons:** for all 7 Castilian items.
  - **Cross-checked:** every layer is clean-cut, and any of these items fits any warrior.
  - **Review sheet:** `documentation/art/a0/fixes/check_clean_cut.png`.
- **Every culture detail stays `PH` until your brief confirms it.**

### 10.2 What art needs in each DES-1b visual brief (1 page each)
Please cover each of these, with sources where possible (or mark them `[VERIFY]`):
1. **Identity in one line:** what a player must feel at a glance.
2. **Silhouette cues:** headwear, shield shape, weapon types, overall bulk. Name the 2–3 things that must read at phone size.
3. **Palette and materials:** dyes and cloth (for example indigo, red, undyed abacá), metals vs organic armor, and status colours.
4. **Rank cues:** how a recruit, a veteran and a leader differ visibly (more metal? specific ornaments? tattoos?).
5. **Body art:** tattoo or paint conventions, if any. Where they go and what they mean. Note anything that must **not** be shown.
6. **Avoid:** stereotypes, anachronisms, and items or symbols from the wrong culture.
7. **Reference sources:** museum pieces, the Boxer Codex plates, period accounts, with page or plate numbers.

**Order of need:** Tagalog polity, then Bandits, then Sigbin, then a Castilian check of the existing kit.

**Fill-in templates** (added 2026-12-15) in `documentation/art/briefs/`: `DES-1b_tagalog_visual_brief_TEMPLATE.md`, `DES-1b_bandit_visual_brief_TEMPLATE.md`, `DES-1b_sigbin_visual_brief_TEMPLATE.md` and `DES-1b_castilian_visual_brief_TEMPLATE.md` (mainly a check of the 7 Castilian items art has already painted). Each lists what its answers unlock and has an item (or body) sheet for every art id it covers.

### 10.3 Proposed art ids for the DES-1 items
Put these in each item's `art` field. Design owns the item ids, names and numbers. Art owns these ids. If you rename an item, its art id stays the same.

| DES-1 slot | Proposed art id (worn layer) | Icon (provisional name) | Status |
|---|---|---|---|
| 1H blade | `weapon_espada_01` (Castilian) | `icon_item_espada` | **Done** (wip); pending your Castilian check §6 |
| 1H blade (local) | `weapon_bolo_01` | `icon_item_bolo` | Blocked: Tagalog brief §7.2 |
| 1H blunt | `weapon_club_01` | `icon_item_club` | Blocked: Bandit brief §6.1 |
| 1H spear | `weapon_sibat_01` | `icon_item_sibat` | Blocked: Tagalog brief §7.1 |
| 2H heavy blade (kampilan) | `weapon_kampilan_01` | | Not started |
| Reach polearm or pike | `weapon_pike_01` | `icon_item_pike` | Blocked: Castilian brief §7.1 (A1+) |
| Bow | `weapon_bow_01` (PH until the Tagalog archer is verified) | | Waiting on the Tagalog brief §7.6 |
| Throwing spear | `weapon_throwing_spear_01`; projectile `proj_throwing_spear_01` | | Not started |
| Arquebus (2H) | `weapon_arquebus_01` | `icon_item_arquebus` | **Done** (wip); pending your Castilian check §6 |
| Light body armor | `armor_body_tagalog_padded_01` (PH) | `icon_item_padded` | Blocked: Tagalog brief §7.4 |
| Light body armor (bandit) | `armor_body_bandit_rags_01` (proposed) | `icon_item_rags` | Blocked: Bandit brief §6.2 |
| Medium body armor (leather) | `armor_body_castilian_buffcoat_01` | `icon_item_buffcoat` | **Done** (wip); pending your Castilian check §6. A slot for it is design's call |
| Heavy metal body armor | `armor_body_castilian_breastplate_01` | `icon_item_breastplate` | **Done** (wip); pending your Castilian check §6 |
| Light head | `helmet_tagalog_putong_01` (head cloth, PH) | `icon_item_putong` | Blocked: Tagalog brief §7.5 |
| Light head (bandit) | `helmet_bandit_rag_01` (proposed) | `icon_item_rag` | Blocked: Bandit brief §6.3 |
| Metal head | `helmet_castilian_morion_01` | `icon_item_morion` | **Done** (wip); pending your Castilian check §6 |
| Metal head (alternative) | `helmet_castilian_cabasset_01` | `icon_item_cabasset` | **Done** (wip); pending your Castilian check §6. A slot for it is design's call |
| Small buckler | `shield_castilian_rodela_01` | `icon_item_rodela` | **Done** (wip); pending your Castilian check §6 |
| Large shield | `shield_tagalog_kalasag_01` (shape PH) | `icon_item_kalasag` | Blocked: Tagalog brief §7.3 |

**"Blocked"** means art can't paint it until that brief section comes back. If you need data to point at something sooner, art can deliver a `PH` placeholder under the same id.
**"Pending your Castilian check"** means it's painted. If your check marks it "change" or "wrong", art repaints it **under the same id**, so your data doesn't change.

**Icons:** the icon files are named after the item for now. When you set item ids, art renames each icon to `icon_item_<your item id>`. Just tell art the mapping, or list the icon in the item's data.

### 10.4 Equipment rules design data must respect
- **Every combat human shares one base body and pose.** Any armor, helmet, weapon or shield fits any warrior, so loot, shops and recruits never need art per combination. Changing a warrior's gear just swaps that slot's art id.
- **Identity layers stay with the warrior:** body (and skin tone), head, hair and beard. Equipment layers come from items. Design doesn't need to specify a warrior's look beyond a `head_pool` or background hint, as in §6.4.
- **Helmets** can hide hair (`hides_hair`) or the beard (`hides_beard`). That's art data, not design data.
- **`hands: 2` weapons** occupy both fists, and the off-hand slot must be empty. Bows and arquebuses are drawn in a held, ready pose.
- **Painted hex tiles (early A3 test):** `tile_grassland_*`, `tile_mud_*`, `tile_forest_*`, `tile_cogon_*`, `tile_rocky_*` (4 variants each) and their skirts, in `documentation/art/a3/tiles/`, plus 8 obstacles (boulder, bush, rocks, tree, log, bamboo, banana, stump), all 5 decals and 2 effect strips in `a3/`, and a first UI kit (wood and parchment panels, buttons, item slots) in `a5/ui_kit/`. Design's terrain list for the A3 biome kit (e.g. cogon grass, lowland forest) decides the final set.
- **Enemy templates** use `"art": { "body": "body_male_01", "head_pool": …, "tint": … }` as in §6.4. Tint presets per faction (cloth colours) come from art's faction style sheets.
- **No female combat bodies** (D-21). Non-combat female characters (events, settlements) need a separate art request when scoped.
- **No text in images.** All item names and descriptions are localisable strings from design.
- **Heads available for `head_pool`:** `head_01` (weathered older man), `head_02` (younger, round face, scar), `head_03` (middle-aged, broad face, broken nose) and `head_04` (younger, narrow face, darker skin). All are bald; any hair (`hair_short_01`, `hair_cropped_01`, or none) and any beard (`beard_full_01`, `beard_short_01`, `beard_moustache_01`, or none) go on any head. That is 4 heads × 3 hair × 4 beard options = 48 looks per body. Long or tied hairstyles wait for the Tagalog brief. A second body, `body_male_02` (leaner, darker skin), takes all the same equipment; pair it with `head_04` until engineering answers Q-ART-01 on skin matching. More skin tones follow that answer.

### 10.5 Two art assets per equippable item (director, 2026-12-15)
Every equippable item has **two separately painted assets**:
1. **The worn layer** (the art id in §10.3), which is how it looks on the character in battle, on the character sheet and on the roster.
2. **The item icon** (`icon_item_<item id>`, 128 × 128), which is how it looks in the inventory, stash, shop, loot, tooltips and equipment slots.

**What this means for design:**
- **Plan art for both.** When you add an equippable item to the data, art makes both assets. An item without both isn't art-complete.
- **Variants:** an item that only changes numbers (e.g. a "fine" version) can reuse both assets. One that should look different needs both new.
- **Icons never show the character.** They show the item alone, so condition, rarity and stats come from the UI (frame colour, text), not the painting.

### 10.6 Colour presets, the Sigbin, and where to see status
- **Colour presets** (the engine recolours cloth per group, ENG-13): Castilian is `todo` (current art is red and ochre; confirm or change it in the Castilian brief §3). Tagalog and Bandit are blocked on their briefs' §3. Enemy templates name the preset in their `art.tint` field (§6.4).
- **The Sigbin** is made of six art pieces (`creature_sigbin_body_01`, `_head_01`, `_jaw_01`, `_tail_01`, `_legs_front_01`, `_legs_back_01`) plus a rig file, all blocked on the Sigbin brief. If your brief needs different parts (e.g. no tail), art raises it with engineering before painting.
- **Live status** of every art id, preset and brief: `documentation/art/asset_manifest.md`. It's updated each time art delivers or a brief comes back.

— Lead Engineering
