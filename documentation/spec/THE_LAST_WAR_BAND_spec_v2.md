# THE LAST WAR BAND
## MASTER GAME DESIGN & TECHNICAL BUILD SPECIFICATION — v2

| Field | Value |
|---|---|
| Document type | Master game design + technical build specification |
| Version | 2.2 (director decisions applied to v2, 2026-12-11) |
| Engine / language | Godot 4.x (stable) / GDScript |
| Platforms | Android (primary, landscape); Windows PC (secondary, kept portable) |
| Genre | Turn-based tactical mercenary-company sandbox RPG |
| Mechanical reference | Battle Brothers (see Part II for exact baseline) |
| Setting | Fictionalized Philippine-inspired archipelago, c. 1565–1575 |
| Visual style | 2D isometric-inspired, hand-painted dark fantasy, layered "paper-doll" characters |
| Business model | Premium, single-player, fully offline |

---

## REVISION NOTES (v2 → v2.2): DIRECTOR DECISIONS

These are director decisions. They are authoritative and supersede any conflicting earlier note, open question or approval, including the v2.1 "company morale" text, which is withdrawn.

- **R-1. Male combat roster (D-21).** Recruitable combat warriors are male. Art produces male body sets only for the combat roster. The shared body outline, rig dimensions, attachment points and equipment compatibility rules are unchanged. There are no gender-based stat modifiers, and slots, combat rules and attribute progression are identical for every warrior. Female characters MAY appear in non-combat roles, events and settlement characters where the setting supports it. *Changed:* 7.0, 7.3, 20.1, Appendix A.
- **R-2. No company morale; economic hardship and desertion only (D-08, D-23).** There is no company morale meter and no per-warrior campaign mood. Individual **combat** morale (9.14) is unchanged. A separate, lightweight **economic hardship** state (7.0a) is driven by unpaid wages and missing provisions. Prolonged hardship raises desertion risk; restoring pay and food lets hardship recover. Hardship never touches combat morale. D-23 (company morale sets starting combat morale) is **rejected**. *Changed:* Part II table, 6.2, 7.0, 7.0a, 7.8, XI, 25.2, XXVI, Appendices A and B.
- **R-3. Stable art filenames (D-22).** Asset filenames are lowercase snake_case with **no `_vNN` suffix**, and game data references them by that stable name. Git holds revision history. *Changed:* 20.3, Appendix A.
- **R-4. Ambition reward (D-24, open).** Ambitions keep a company-wide morale-related reward, but its form is **undecided**. A temporary starting-morale bonus is a candidate and MUST NOT be implemented until its interaction with combat morale (9.14) is defined. *Changed:* Part II table, 6.2, Appendix A.
- **R-5. Deserter equipment (D-25).** This follows BB's difficulty-based behaviour, as checked by the director. By default the deserter leaves and their equipment returns to the stash. A harder difficulty MAY make deserters take their equipment. It's a data-driven difficulty parameter. *Changed:* 7.0a, Appendix A.
- **R-6. Ritual-specialist background (D-27, open).** The playable "babaylan" background is withdrawn pending research. Historical *babaylan*/*baylan* (Visayan) and *catalonan* (Tagalog) were predominantly women. Male practitioners are documented regionally: *asog* in Visayan sources and *bayog*/*bayoguin* in Tagalog sources. Those sources describe them as dressing as women for ritual. A male-compatible background MUST use region-specific terms and cited sources, and MUST NOT present any of these as a generic male occupation. *Changed:* revision note 9, 5.1, 7.3, XIV, Appendices A and B, `data/_sources.md`.
- **R-7. Open items stay open.** Q-ENG-03 to Q-ENG-09 (handoff documents) and every Appendix A entry not marked DECIDED stay open. A "recommended default" is a working assumption for building, **not** an approval.

## REVISION NOTES (v1 → v2)

Read this first. Each change gives its reason, so the reasoning stays with the document.

**Structural / design gaps closed**

1. **Reference baseline defined (Part II).** v1 said "Battle Brothers" without saying which version. Several of the systems v1 asks for only arrived in DLC: the Webknecht, Unhold and Lindwurm analogues (*Beasts & Exploration*), barbarians and origins (*Warriors of the North*), and firearms and the retinue (*Blazing Deserts*). If the baseline isn't defined, "faithful" can't be tested. v2 names the baseline and lists what's in and out.
2. **Missing core Battle Brothers systems added.** These are late-game **crises** (BB's main late-campaign driver), **ambitions** (the company goals that drive early renown), **origins/scenarios**, the **deployment formation and reserve**, **day/night** combat visibility, **named/legendary items** and **legendary locations**. Without crises and ambitions, the "open-ended sandbox" has no mid- or late-game shape.
3. **The time model is now explicit.** v1 asked for wages, provisions, repairs and contract time limits but never defined the campaign clock. v2 defines daily ticks.
4. **Normative language (MUST / SHOULD / MAY).** v1 mixed "should", "may" and "must" loosely. Claude Code can't tell a requirement from a suggestion, so v2 uses RFC 2119 meanings.
5. **Decision register added (Appendix A).** v1's Rule 11 says to flag missing decisions, but v1 left about 20 of them open. v2 lists each one with a recommended default, so building isn't blocked.

**Setting / history corrections**

6. **The era is narrowed to c. 1565–1575.** v1 said "late 15th and early 16th centuries", but no Castilian expedition reached the islands before 1521 (Magellan), and lasting Spanish settlement began in 1565 (Legazpi). The 1565–1575 window puts everything v1 wants in one decade: the Legazpi expedition, the Maynila/Tondo polities before and around 1571, the established Maguindanao sultanate, the Visayan "Pintados", and the 1574 corsair attack on Manila led by Limahong. That attack is a real anchor for the Wokou Corsairs.
7. **Alupihan fixed.** *Alupihan* is Tagalog for **centipede**, not spider, so v1's "giant spider-like" Alupihan would read as wrong to Filipino players. v2 makes the Alupihan a giant centipede. If a web-control creature is still wanted, it gets a separate creature (see 5.2).
8. **Exonym faction names flagged.** "Moro" (from Spanish *moros*, "Moors") and "Pintados" ("painted ones") are Spanish names for these peoples, and the peoples themselves would not have used them in 1570. v2 keeps them as the **Castilian-perspective / UI working names** and requires an in-world self-name for each faction (Decision D-11).
9. **Two hostile groups reframed to avoid harmful stereotypes.**
   - *Headhunting Tribesmen* → **Blood-Feud Raiders**. Headhunting was practiced by several groups across the islands, Visayans included, so it is not a Cordillera trait. v1 drew the "barbarian enemy" and the Highland Clans faction from the same people, which casts one real people as the game's savages. The raiders are now a multi-origin outlaw band defined by feud and exile, not by ethnicity.
   - *Babaylan Insurgents* → **Cult of the Devouring Moon** (working name). Babaylan were ritual specialists, predominantly but not exclusively women (male practitioners, e.g. Visayan *asog*, are documented; see 7.3 and R-6), and in the 1620s some later led revolts against Spanish rule (e.g. Tamblot in Bohol). Mapping them onto BB's cultists makes indigenous spiritual leaders, and anti-colonial resistance, the evil cult. v2 makes the cult a fictional apocalyptic sect tied to the Bakunawa myth. Ritual specialists appear in events and (subject to D-27) as a regionally named recruitable background, not as an enemy faction.
10. **The Highland Archer is flagged as likely ungrounded.** Sources on Cordillera warfare stress spears (thrust and thrown), head-axes and long shields rather than archery. v2 marks this for research before content is made.
11. **Throwing weapons are raised in priority.** Thrown spears were a major ranged weapon in many island contexts, and BB already supports throwing weapons, so this is a faithful mechanic with a grounded setting.
12. **Local gunpowder noted.** Bronze swivel guns (*lantaka*) and local cannon founding (e.g. Panday Pira, associated with Rajah Sulayman's Maynila) mean firearms aren't solely Castilian. They're added as rare or stationary content, not as a new system.

**Production / technical corrections**

13. **Character animation is now BB-faithful and far cheaper.** v1 asked for idle, move, attack, hit and death animations per character, which is far beyond what BB does. BB uses layered paper-doll sprites (body, head, armor, helmet, weapon, shield) with tweened motion. v2 adopts that approach. This is the single biggest scope reduction in the document.
14. **Android process death handled.** v1 mirrored BB's rule of no saving during combat. Android kills background apps, though, so a phone call mid-battle would lose the battle. v2 requires an automatic **combat suspend snapshot**.
15. **Phase dependency bug fixed.** v1's Phase 1 combat needs weapon AP costs and skills, but weapons only arrive in Phase 2. v2 moves minimal item definitions into Phase 1.
16. **Autoload naming collision fixed.** `EventManager` (narrative events) and `event_bus.gd` (signals) would both be called "events". They're renamed to `StoryEventManager` and `SignalBus`.
17. **Determinism tightened.** v2 uses separate seeded RNG streams per subsystem, so adding a loot roll doesn't change world generation for the same seed, and integer math for combat rules.
18. **A test framework is named.** v1 required tests but named no framework. v2 uses GdUnit4, run headless in CI (GitHub Codespaces / Actions).
19. **Mobile "hover" replaced.** BB depends on hover tooltips for hit-chance breakdowns, so v2 defines long-press and a preview-before-confirm flow.
20. **An MVP vertical slice is defined before the full roadmap.** Battle Brothers took a small professional team years to build. An honest scope assessment is in Part XXV.

**IP**

21. BB is now treated as an **internal** reference only. Store listings, marketing and in-game text must not use "Battle Brothers" or BB's creature names (Webknecht, Nachzehrer, Unhold, Lindwurm). Those names appear in this document only as mechanical cross-references. *(This isn't legal advice. Get a lawyer's review before launch, including a trademark search on the title.)*

---

# PART I — PROJECT DIRECTIVE

## 1.0 Normative Language

- **MUST / MUST NOT**: a hard requirement. Violating it is a defect.
- **SHOULD / SHOULD NOT**: the expected default. Deviating needs a documented reason in `documentation/decisions.md`.
- **MAY**: optional.
- **[DECISION D-xx]**: an open decision. Use the recommended default in Appendix A until it's overridden.
- **[VERIFY]**: a claim that MUST be checked against sources before it becomes content or a formula.

## 1.1 Vision

The Last War Band is a mercenary-company management and tactical combat game set in a fictionalized archipelago in the decade the Castilian expedition arrives. Rival rajahs, sultanates, highland communities, Visayan island polities, foreign corsairs, outlaws and rare supernatural horrors compete for land, trade and survival.

The player commands an independent company that belongs to no faction. The game reproduces the **structure, systems and player experience of Battle Brothers**: individual warriors, permanent death, equipment-driven progression, a procedural open world, contracts, and dense hex tactics. All of it sits in an original setting with original content.

Player verbs: travel, visit settlements, recruit and dismiss, equip, manage money, food and wages, take contracts, fight, loot, heal, repair, level up, manage relations, survive escalating threats, and lose people permanently.

## 1.2 Non-Negotiable Principle

**Battle Brothers gameplay, different setting.**

*Changes:* setting, geography, factions, characters, enemies, equipment, lore, events, contracts, audio, UI presentation.

*Does not change:* company structure, open-world campaign, hex turn-based combat, attribute/perk progression, equipment and inventory model, company economy, contract model, permadeath, procedural events, the strategic weight of equipment and positioning.

You MUST NOT add unrelated systems to make the game look different. You MUST NOT replace the core loop with another RPG structure.

## 1.3 IP and Originality

- BB is a **mechanics reference only**. All code, art, audio, text, names, maps and UI MUST be original.
- You MUST NOT copy BB source code, sprites, UI art, music, SFX, text, character or faction names, maps or exact visual compositions.
- Numeric tuning SHOULD start from documented BB values where they're verified (Part IX), then be tuned independently through simulation (26.3).
- Player-facing text, store listings and marketing MUST NOT name Battle Brothers or use its creature names. *(Comparisons in press coverage are outside the developer's control and fine.)*

---

# PART II — REFERENCE BASELINE (NEW)

## 2.0 Which Battle Brothers

The mechanical baseline is **Battle Brothers base game plus the systems listed as IN below**. Anything not listed is OUT for 1.0 unless Appendix A changes that.

| System | BB source | 1.0 status | Notes |
|---|---|---|---|
| Hex tactical combat, AP, fatigue, morale, head/body, armor | Base | **IN** | Core |
| Attributes, talents (stars), level-ups, perks | Base | **IN** | |
| Backgrounds, traits | Base | **IN** | |
| Injuries (temporary + permanent) | Base | **IN** | |
| Contracts, renown, faction relations | Base | **IN** | |
| Ambitions | Base | **IN** | Company goals → renown + a company-wide morale-related reward (form pending, D-24) |
| Late-game crises | Base | **IN** | Setting-specific crises, see 6.3 |
| Named/legendary items | Base | **IN** | Small pool at 1.0 |
| Day/night vision in combat | Base | **IN** | |
| Webknecht / Unhold / Lindwurm-style beasts | *Beasts & Exploration* | **IN** | Via local creatures |
| Legendary locations | *Beasts & Exploration* | **IN (small)** | 1–3 at launch |
| Beast-part crafting (taxidermist) | *Beasts & Exploration* | OUT (post-1.0) | [D-09] |
| Barbarian-style enemies | *Warriors of the North* | **IN** | As Blood-Feud Raiders |
| Origins / scenarios | *Warriors of the North* | **IN (1 origin)** | System supports more |
| Firearms | *Blazing Deserts* | **IN** | Arquebus, lantaka |
| Retinue / followers | *Blazing Deserts* | OUT (post-1.0) | [D-09] |
| Individual mood system | Later update | **OUT (deferred) [D-08]** | No company morale either. Economic hardship and desertion only (7.0a) |
| Paid sea passage between ports | — | **IN** | Archipelago requirement; see 3.5 |

[VERIFY] Confirm the DLC attribution above during the mechanics research task (Part XXIX-B).

## 2.1 Terminology Map (BB → LWB)

| BB concept | LWB term (working) |
|---|---|
| Brother / company | Warrior / war band |
| Crowns | [D-16] (default: "gold", shown as a coin icon) |
| Renown | Renown |
| Noble houses / city states | Major factions (Part IV) |
| Brigands | Bandits |
| Barbarians | Blood-Feud Raiders |
| Cultists | Cult of the Devouring Moon |
| Webknecht role | Gagamba-type creature [D-13] |
| Nachzehrer role | Busaw |
| Unhold role | Kapre |
| Lindwurm role | Bakunawa (lesser spawn) |
| Direwolf role | Sigbin |

---

# PART III — WORLD AND SETTING

## 3.0 Era

**c. 1565–1575.** In-world history is fictionalized. Factions are inspired by real polities, not reproductions of them.

Anchor events that MAY inspire crises and events (fictionalized, renamed):

- 1565: the Castilian fleet arrives and founds its first settlement in the Visayas.
- c. 1570–1571: the Castilians move against the Manila Bay polities.
- 1574: a large corsair fleet attacks the new Castilian city.

## 3.1 Cultural Integrity Rules

1. Different island cultures MUST NOT be treated as interchangeable in weapons, dress, belief, political structure or military practice.
2. Every faction, unit and item concept MUST cite at least one source in `data/_sources.md` before final content is made. Placeholder content is exempt.
3. Primary reading list: William Henry Scott, *Barangay: Sixteenth-Century Philippine Culture and Society* (the core source for this era); the Spanish primary accounts it draws on (e.g. the Boxer Codex, Pigafetta for 1521 context). [VERIFY] Add region-specific sources per faction.
4. No real ethnic group may be cast as a hostile NPC *category*. Hostile groups are defined by conduct (outlawry, piracy, cult membership), not ethnicity.
5. Indigenous religion and Islam MUST be depicted with respect. No faction's faith is the "evil" side. The supernatural is folkloric horror, not a judgment on any belief system.
6. Before release you SHOULD have the setting reviewed by Filipino readers, ideally including people from Cordillera, Visayan, Tagalog and Mindanao Muslim communities.

## 3.2 Geography

The world is a set of **islands**. 1.0 ships **one archipelago region** containing 3–5 islands of different sizes. Later regions are expansions.

Each region has its own terrain mix, resources, faction presence and encounter tables.

Terrain types: coast, grassland/cogon, lowland forest, highland forest, mountain (impassable peaks plus passable highlands), river, marsh/mangrove, rice terraces (highland settlements), ruins, roads and trails.

## 3.3 World Generation

Generation runs at campaign creation from a **campaign seed**, in this order:

1. Island shapes (noise + falloff).
2. Elevation → biomes.
3. Rivers (flow downhill to the coast).
4. Settlement placement (scored by site: coast, river mouth, highland valley).
5. Faction territory (seeded growth from capitals).
6. Roads (pathfind between settlements by terrain cost; merge shared segments).
7. Ports and sea lanes (port settlements connected by a sea-lane graph).
8. Special and legendary locations.
9. Hostile camps and encounter zones.
10. Trade goods and resources per settlement.

Hard validation (MUST hold, or the generator retries with seed+1 and logs it):

- Every settlement is reachable from the player start by land or sea lane.
- No road dead-ends unless it ends at a location.
- Every island with a settlement has at least one port, or is connected by land.
- Every faction has ≥2 settlements and exactly 1 capital.

## 3.4 Overworld Presentation

The overworld uses 2D isometric-inspired art and shows terrain, settlements, roads, the company, roaming parties (within vision), locations, faction borders (toggle) and the travel path.

Camera: drag to pan, pinch to zoom, double-tap a settlement to focus, and a "center on company" button. Labels MUST stay readable at the minimum supported screen size (24.1).

## 3.5 Travel

- Continuous, BB-style movement. The player taps a destination, the path is computed on a navigation graph, and time passes while the company moves.
- Speed is affected by terrain, roads (faster), night (BB-style vision reduction), and party modifiers (backgrounds, perks).
- **Sea travel:** at a port, the player pays a fare to sail to a connected port. Days pass, provisions are consumed and the company arrives. You MAY roll one sea event per voyage. You MUST NOT build naval combat or a ship-management layer.
- Time controls: pause, 1×, 2×. Entering a settlement or encounter auto-pauses.
- Encounters: roaming hostiles, faction patrols, caravans, events, locations, ambushes, contract targets.

---

# PART IV — MAJOR FACTIONS

## 4.0 Faction Requirements (all five)

Every faction MUST have the following:

- id
- self-name and Castilian exonym [D-11]
- banner/colors
- capital + settlements
- unit roster (tiered)
- equipment pool
- recruit background weights
- market inventory weights
- relations matrix row
- contract templates
- patrol templates
- faction events
- **one signature tactical identity** (below), so that fights against different factions *play* differently, not just look different

Unit lists below are **provisional categories**, not final names or historical claims. All [VERIFY].

## 4.1 Highland Clans (Cordillera-inspired)

- **Identity:** autonomous highland communities in mountain valleys and rice terraces. There's no central ruler, and inter-community feuds are common.
- **Tactical identity:** defensive terrain and height advantage, long shields, spear walls, aggressive head-axe counterattacks. Few ranged units.
- **Equipment direction:** spears (thrusting and thrown), head-axes, long wooden shields, minimal armor. [VERIFY] Archery prevalence: the default is *no* dedicated archer unit; use thrown-spear skirmishers.
- **Units:** Community Militia, Spear Skirmisher (thrown spears), Shield Warrior, Axe Warrior, Veteran, Champion.

## 4.2 Tagalog Polities — "Rajahnate" (Maynila/Tondo-inspired)

- **Identity:** Manila Bay trading polities under datu and rajah lineages, with wealthy ports, Chinese and Bornean trade links, and gunpowder workshops.
- **Tactical identity:** balanced lines plus access to trade-imported arms. This is the most "complete" roster, and its fortified settlements are the only places that MAY field a lantaka.
- **Units:** Militia, Spearman, Shield Warrior, Archer [VERIFY], Household Warrior, Royal Guard, Lantaka Crew (settlement defense only).
- **Note:** "Rajahnate" is a modern historiographical label. It's acceptable as a fictional name; it gets a self-name per [D-11].

## 4.3 Southern Sultanate — "Moro" (Maguindanao-inspired)

- **Identity:** an Islamic sultanate in the southern river and coastal lowlands, with an established court, maritime trade and a warrior aristocracy.
- **Tactical identity:** the best local armor (brass and horn plate-and-mail [VERIFY]), elite heavy infantry, and kampilan two-handers. Fewer but stronger units.
- **Units:** Militia, Spearman, Shield Warrior, Kalis Fighter, Kampilan Champion, Armored Guard, Lantaka Crew (defense).
- **Note:** "Moro" is a Spanish exonym (from *moros*), reclaimed today in "Bangsamoro". In-world, Castilian characters MAY use it; the faction's self-name MUST be different [D-11]. The kalis/kris was used widely in the islands, not only in the south.

## 4.4 Castilian Expedition

- **Identity:** a small, under-supplied foreign expedition (hundreds of soldiers, not thousands) that relies heavily on **local allies and auxiliaries**. This is historically important and a good source of contract play.
- **Tactical identity:** the best metal armor, pike-and-shot, and firearms. They're always outnumbered, so they hire mercenaries, which gives the player a natural employer.
- **Units:** Auxiliary (local), Recruit, Rodelero (sword-and-buckler), Pikeman, Arquebusier, Armored Veteran, Officer.
- **Firearms:** these are BB-style ranged weapons: a long reload (multi-turn or high AP), high armor damage, poor accuracy at range, and a morale effect. They are not a separate shooting system. Crossbows MAY appear as rare, older Castilian gear.

## 4.5 Visayan Island Confederation — "Pintados" (Visayan-inspired)

- **Identity:** island polities linked by alliance and marriage, with tattooed warrior elites (the tattoos earned in battle) and fleets of raiding ships.
- **Tactical identity:** fast and aggressive. Raiding, ambush deployments, throwing weapons, light armor and high initiative.
- **Units:** Militia, Spear Thrower, Shield Warrior, Raider, Tattooed Veteran, Confederation Guard.
- **Note:** "Pintados" is the Spanish name ("painted ones"). The self-name follows [D-11]. Tattoo rank is a strong visual identity, and it MAY map to unit tier.

## 4.6 Faction Relations

- Each pair of factions has a value from −100 to +100, bucketed into **At War / Hostile / Neutral / Friendly / Allied**.
- The world generates conflicts on its own: wars break out, raids happen and alliances shift, driven by a weekly strategic tick (17.1).
- Relations affect settlement access, contract availability, prices, patrol hostility, recruitment and territory.
- **Player relations** with each faction are separate (Part XVI). The player MUST NOT be locked into a faction.

---

# PART V — HOSTILE NPCs

## 5.0 Requirements

Every hostile group MUST have:

- party templates by difficulty tier
- equipment pools or creature abilities
- an AI behavior profile
- loot tables
- spawn rules (region, biome, campaign day, crisis state)
- encounter text
- retreat and pursue rules

All hostile groups use the shared combat engine.

## 5.1 Human Hostiles

**Bandits (BB: Brigands).** Outlaws on roads and in the wilderness. Units: Thug, Raider, Archer/Slinger [VERIFY], Veteran, Leader. AI: opportunistic, targets the weak, and routes early.

**Blood-Feud Raiders (BB: Barbarians).** *Replaces v1 "Headhunting Tribesmen".* These are outcast warbands of exiles, feud-sworn men and deserters of **any** origin, and they live by raiding. Headhunting MAY appear as a practice of this group in events, never as an ethnic trait. Units: Raider, Feud-Sworn, Veteran, Heavy Raider, Raid Chief. AI: aggressive, charge-heavy, with high morale while their chief lives.

**Wokou Corsairs (BB: sea raiders).** Multinational East and Southeast Asian pirates. *Historical anchor:* the 1574 Limahong fleet. Units: Corsair, Corsair Archer, Veteran, Armored Corsair, Captain. They spawn near coasts, ports and sea lanes, and MAY land as a **crisis** (6.3). AI: coordinated, focus fire, and retreat to their ships when losing.

**Cult of the Devouring Moon (BB: Cultists).** *Replaces v1 "Babaylan Insurgents".* A fictional apocalyptic sect that worships the Bakunawa and seeks to let it swallow the moon. Its members come from every faction and class. Units: Initiate, Zealot, Moon-Priest, Veteran, Hierophant. AI: suicidal zeal, ritual buffs, and they MAY summon or attract Bakunawa spawn. **Babaylan** and other regional ritual specialists appear elsewhere as neutral or positive event characters. A male-compatible, regionally named ritual-specialist recruit background is pending research (D-27, 7.3).

## 5.2 Supernatural Hostiles

These are rare and dangerous, and they follow BB's monster philosophy: unique mechanics inside the shared engine.

| Creature | Folklore basis | Mechanical reference | Gameplay role |
|---|---|---|---|
| **Alupihan** | Tagalog for *centipede*; a giant venomous centipede | Webknecht (*partial*) | Poison bite, grapple/pin ("coiled" status), burrow-ambush deployment, pack spawns of smaller young. No webs. |
| **Gagamba** *(new, [D-13])* | Tagalog for *spider*; a monstrous giant spider | Webknecht | Web (immobilize), ambush, swarms. Fills the web-control role v1 wanted. |
| **Busaw** | Bukidnon/Manobo corpse-eating ghoul [VERIFY] | Nachzehrer | Eats corpses to heal and grow; dangerous in close quarters. |
| **Kapre** | Tree-dwelling giant | Unhold | High HP, heavy sweeps, knockback, grab-and-throw. Folklore Kapre are often tricksters rather than killers: the hostile ones are *enraged* (events MAY explain why). |
| **Bakunawa (spawn)** | Moon-eating sea serpent | Lindwurm | Coastal and marsh only; segmented body (head and tail occupy hexes); devour attack. **The full Bakunawa is too large for a battle map.** Fight its spawn, and reserve the great serpent for a crisis or legendary-location finale. |
| **Sigbin** | Visayan night creature, walks backwards, drinks from shadows | Direwolf | Fast pack hunters, flank isolated units, night-only bonus, slips away when wounded. |

Reserved for expansions (not 1.0): aswang, tikbalang, manananggal, diwata-touched locations, ancestral dead (an analogue of BB's Ancient Dead).

---

# PART VI — CORE LOOP AND CAMPAIGN STRUCTURE

## 6.0 Loop

View the map → choose a destination → travel → encounters and events → settlement (contracts, market, recruits, healing, repair) → objective → battle → loot, injuries, XP → pay and reputation → repeat.

Contracts are optional. There is no linear story.

## 6.1 Time Model (NEW)

- The **campaign day** is the base tick. Day and night are phases of the day.
- **Daily:** wages are paid, provisions are eaten, injuries heal, equipment is repaired from tools, and settlement stock regenerates partially.
- **Weekly:** the strategic world tick (faction relations, war declarations, party spawning, crisis checks).
- Contract time limits are counted in days.

## 6.2 Ambitions (NEW, BB base system)

- The player picks one company goal at a time from an offered set (e.g. "Have 12 warriors", "Earn 5,000 gold", "Defeat a Kapre", "Gain Friendly relations with any faction").
- Completing an ambition grants renown and a company-wide morale-related reward. **Its form is pending (D-24).** A temporary starting-morale bonus is a candidate, but it MUST NOT be implemented until its interaction with the combat morale rules (9.14) is defined. Until then, ambitions grant renown only. Ambitions are data-driven.

## 6.3 Late-Game Crises (NEW, BB base system)

From a configurable day (default ~day 100–150 [D-06]), one crisis begins. The world shifts toward it, contracts and parties spawn around it, and it ends after a threshold of defeats. Proposed crises:

1. **The Conquest:** the Castilian Expedition is reinforced and launches a campaign of conquest, and the factions split into resistance and collaboration. *(BB: Noble War analogue.)* Both sides hire the player.
2. **The Corsair Armada:** a great corsair fleet lands across the coasts. *(BB: Greenskin Invasion analogue.)*
3. **The Devouring Moon:** the Cult reaches its peak, eclipses recur, supernatural spawn surges, and Bakunawa spawn come ashore. *(BB: Undead Scourge analogue.)*

Crises are data-driven sets of spawn modifiers, contract templates, events and victory conditions, not bespoke code.

## 6.4 Origins (NEW)

- 1.0 ships **one origin** (default: "Remnants", a small, battered band starting with a few veterans and debt [D-07]).
- The system MUST support more origins as data: starting roster, gold, items, modifiers, unique rules.

## 6.5 Progression and Scaling

Difficulty rises with campaign day and company strength (BB-style). The scaling formula is a [VERIFY] research item. Until it's verified, use a transparent placeholder, `party_budget = base × (1 + day × k) × difficulty_mult`, and document it.

---

# PART VII — COMPANY MANAGEMENT

## 7.0 Company

The company holds funds, inventory, provisions, tools, medicine, ammunition, roster, formation, renown, **economic hardship state (7.0a)**, faction relations, ambitions and history.

- **Recruitable combat warriors are male (D-21).** Every warrior uses the same equipment slots, combat rules and attribute progression. There MUST NOT be gender-based stat modifiers. Female characters MAY appear in non-combat roles (events, settlement characters, contract givers) where the setting supports it.

- **Roster cap:** 20. **Deployed in battle:** up to 12 [D-05]. The rest are in reserve and don't fight.
- **Formation screen:** a BB-style grid for front line, back line and reserve. Deployment uses the formation.

## 7.0a Economic Hardship and Desertion (D-08, D-25, D-26)

This is a lightweight campaign-level mechanism that carries the economic consequences of unpaid wages and missing provisions. **It is not a morale system.**

- **Separation from combat morale:** individual combat morale (9.14) is unchanged and exists only in battle. Hardship MUST NOT change any warrior's combat morale state, and combat morale MUST NOT carry into the campaign.
- **Inputs:** each day wages go unpaid (fully or partly) and each day the company has insufficient provisions add to hardship.
- **Recovery:** once wages and provisions are restored, hardship recovers over time.
- **Desertion:** prolonged hardship raises desertion risk. A desertion check MAY remove a warrior. A deserter is removed from the roster (status `dismissed`, cause `deserted`) and recorded in the company history.
- **Deserter equipment (D-25):** this is controlled by a difficulty parameter, `deserter_takes_equipment`. **Default (Easy and Normal behaviour): `false`, so equipment returns to the stash.** A harder difficulty MAY set it to `true`, if and when difficulty settings are defined (D-17, Q-ENG-08). Hard-difficulty behaviour MUST NOT be the default.
- **Presentation:** the UI shows that the company is in hardship and why (unpaid wages, no provisions), and warns of desertion risk. It MUST NOT be shown as a morale meter.
- **MUST NOT:** a company morale meter, per-warrior mood, daily mood events, personality simulation, or happiness calculations.

**Tuning parameters: all PENDING (D-26, balancing).** They live in data (`data/company/hardship.tres`), never in code. Until design supplies them, engineering uses values tagged `PLACEHOLDER` for tests only. They aren't approved and must not ship.

| Parameter | Status |
|---|---|
| Hardship levels and their thresholds | PENDING (design) |
| Hardship accumulation per unpaid day / per unfed day | PENDING (design) |
| Recovery rate after wages and provisions are restored | PENDING (design) |
| When desertion checks occur (daily, at level change, …) | PENDING (design) |
| Desertion probability per level and duration, and any modifiers (traits, backgrounds) | PENDING (design) |
| `deserter_takes_equipment` per difficulty | DECIDED for default (`false`); other difficulties PENDING |

## 7.1 Warrior Record (MUST)

- id
- name
- background_id
- level
- xp
- base attributes
- talent stars per attribute
- trait_ids
- perk_ids
- unspent perk points
- injuries (temporary + permanent)
- hp
- fatigue state
- equipment slots
- bag slots
- daily wage
- hire day
- kills
- battles
- status (active / reserve / dead / dismissed)

## 7.2 Attributes (BB model)

The attributes are Hitpoints, Fatigue (max), Resolve, Initiative, Melee Skill, Ranged Skill, Melee Defense and Ranged Defense.

- Each attribute has 0–3 **talent stars** that raise its level-up roll range (BB).
- On level-up the player picks **3 of the 8** attributes to raise, each rolled within its range [VERIFY ranges]. The player gets 1 perk point per level up to the BB cap [VERIFY]. Veteran levels past the cap give small gains.

## 7.3 Backgrounds (data-driven)

Each background defines attribute modifiers, hire cost, wage, starting gear pool, trait weights, events and recruit locations.

Proposed seeds:

- farmer
- fisher
- hunter
- pearl diver
- slave/debt-bondsman (*alipin*; handle with care)
- freeman (*timawa*)
- warrior noble (*maharlika*, Tagalog; *timawa* also marked Visayan warrior status [VERIFY])
- ritual specialist: **PENDING D-27.** Regional name and description to come from research (e.g. Visayan *asog*, Tagalog *bayog*/*bayoguin* [VERIFY]). Not a generic "babaylan" background
- smith
- trader
- deserter
- sailor
- Castilian deserter
- Chinese merchant's guard
- exile

All recruitable backgrounds produce male warriors (D-21). A ritual-specialist background MUST:
- be compatible with the male-only roster;
- use the term attested for its region and recruit only in that region (regional terms are not interchangeable);
- not present babaylan, or any regional term, as a generic male occupation across all regions;
- preserve the documented nuance (e.g. the sources describe male practitioners as adopting women's dress for ritual);
- cite credible sources in `data/_sources.md`.

Female babaylan and *catalonan* MAY appear as event and non-combat characters.

## 7.4 Traits, 7.5 Perks

- Traits: positive, negative and neutral; data-driven.
- Perks: tiered rows unlocked by level, with prerequisites, chosen by the player, and persistent. Perk definitions MUST be data (`effects[]` of typed modifiers or hooks). New perks MUST NOT need changes to the character schema.

## 7.6 Death (MUST)

- On death: remove from the roster, record in the **Fallen** ledger (name, background, level, kills, battles, cause, date, place), and resolve equipment through the loot rules (9.17).
- There is no routine resurrection. You MAY add a single rare event-based exception only by changing the decision register.

## 7.7 Recruitment / 7.8 Dismissal

- **Recruitment** depends on settlement type, faction, region, conditions and events. Before hiring, the player can see the background, visible traits, cost, wage and partial attribute info. BB-style hidden information is allowed; a "try-out" fee reveals more.
- **Dismissal** removes the warrior, returns their equipment to stash, and MAY apply BB-style compensation. (BB's effect of dismissal on the rest of the company runs through mood, which is deferred under D-08. No substitute effect is added.)

---

# PART VIII — EQUIPMENT AND INVENTORY

## 8.0 Item Model

- Each item is a definition (static) plus an instance (durability, owner, named-item rolls).
- Categories: weapon, shield, helmet, body armor, ammunition, accessory [D-10], tools, medicine, provisions, trade goods, special loot.

## 8.1 Weapons

Each weapon defines:

- name
- family
- hands (1/2)
- damage min/max
- armor damage %
- armor-ignore %
- hit modifier
- range
- reach/polearm flag
- skills[]
- per-skill AP and fatigue cost
- durability
- value
- tier
- faction pools
- art layer id

Families:

- sword
- kampilan (two-handed)
- kalis/kris
- bolo/cleaver
- spear
- pike
- polearm
- head-axe/axe
- club/mace
- dagger
- bow
- throwing spear
- throwing weapons
- arquebus
- crossbow (rare, Castilian)

Each family MUST have distinct skills, as in BB (e.g. spear: thrust + spearwall; two-handed sword: split/swing; arquebus: shoot + reload).

## 8.2 Armor / 8.3 Shields

- Head and body armor are separate, each with durability and a **fatigue penalty** (BB: heavier armor reduces max fatigue and initiative).
- Shields: durability, melee and ranged defense, skills (shieldwall, knock back), and they can be destroyed by axes.

## 8.4 Inventory

- Warrior slots: main hand, off hand, head, body, accessory, plus BB-style **bag slots** (swap weapons in combat for AP).
- A company stash with a size limit [VERIFY BB stash size].
- Operations: equip, swap, move to and from stash, buy, sell, loot and repair, all through `InventoryService` functions that can be unit-tested without UI.

## 8.5 Named Items (NEW)

Rare items with an original name, randomized stat rolls within bounds and unique art. A small pool ships at 1.0.

---

# PART IX — TACTICAL COMBAT ENGINE (CRITICAL)

## 9.0 Rules

- This is the highest-priority system. It MUST reproduce BB's structure and MUST NOT be simplified into a generic RPG.
- It uses a **true hex grid** (axial coordinates internally) and MUST NOT use square tiles or a hex overlay on square logic.
- Combat rules MUST be pure GDScript with no Node dependency, so they can run headless.

## 9.1 Battlefield

Each hex has:

- axial coordinates (q, r)
- terrain type
- height level (0–3)
- occupant id
- movement cost
- blocks-LOS flag
- defense modifiers
- special flags

Grid services:

- neighbors
- distance
- ring/range
- A* pathfinding
- reachable set by AP
- LOS (hex line with height)
- zone of control
- surround count

## 9.2 Map Generation

Maps are built from context (biome, encounter type, time of day, enemy type, contract objective). Map size is ~32×32 hexes [VERIFY BB size, and test readability on a phone].

Validation: spawn zones are reachable, there's no sealed pocket, and both sides can reach each other.

## 9.3 Combatant

A combatant is built from a warrior record or enemy template **plus an equipment snapshot**. It holds:

- team
- position
- AP
- fatigue
- HP
- head and body armor
- morale state
- status effects
- skills
- controller (player/AI)

When combat ends, it **writes back** HP, injuries, durability, XP, death and loot to the campaign records. The combatant is never the persistent record itself.

## 9.4–9.8 Turn Structure, AP, Movement, ZoC, Surrounding

- **Initiative:** individual turn order. Initiative is reduced by accumulated fatigue (BB). "Wait" moves the unit later in the round at a penalty [VERIFY]. Dead or fled units are skipped.
- **AP:** BB uses 9 AP per turn [VERIFY]. Skills carry their own AP and fatigue costs from item data.
- **Movement:** cost by terrain and height (moving uphill costs more), plus fatigue per hex.
- **Zone of control:** leaving a hex adjacent to an enemy provokes a free attack (BB). This is identical for AI and player.
- **Surrounding:** each adjacent enemy beyond the first gives attackers a hit bonus (commonly cited as +5% each [VERIFY]). Perks modify it.

## 9.9–9.12 Attack Resolution (centralized)

There is one `AttackResolver` pipeline:

1. legality
2. hit chance
3. roll
4. hit location (head/body)
5. armor damage
6. HP damage
7. injury check
8. status effects
9. morale triggers
10. death

Hit chance uses skill − defense plus modifiers (height, surround, perks, traits, shields, range, cover, night), **clamped** to BB's bounds (commonly cited as 5–95% [VERIFY]).

The UI MUST show the final % and an itemized breakdown (19.6).

Head and body: a base head-hit chance (commonly cited as 25% [VERIFY]) that skills and perks modify. Armor and HP damage are computed separately, and armor-ignore applies per weapon.

**Determinism:** the same seed and inputs MUST give the same result. Rules use integer math (percent × 100), not floats.

## 9.13 Fatigue

Fatigue accumulates from actions, movement and being hit, and is recovered per turn (commonly cited as 15/turn [VERIFY]). Max fatigue is reduced by armor weight. Actions are unusable if their fatigue cost would exceed the remaining fatigue.

## 9.14 Morale

States: Confident / Steady / Wavering / Breaking / Fleeing, applying to all sides.

Morale is checked on:

- ally deaths nearby
- a leader's death
- heavy damage
- being surrounded
- frightening enemies
- an enemy fleeing (boosts morale)

Fleeing units move toward the map edge and MAY rally.

## 9.15–9.16 Injuries and Status Effects

- **Injuries:** temporary injuries from damage thresholds by damage type (cut, pierce, blunt, burn) [VERIFY BB model], and permanent injuries on a near-death survival. Injuries are data-driven, apply real penalties, have healing times and are saved.
- **Status effects:** reusable data with id, duration, triggers, modifiers, stacking and expiry. Includes bleeding, poisoned, webbed, coiled (Alupihan), stunned, dazed, knocked back, disarmed, morale states, and the night vision penalty.

## 9.17 Resolution and Loot

Outcomes: victory, defeat, retreat (units leave via the map edge, BB-style), objective complete.

Loot: equipment from the dead drops with a durability-based chance [VERIFY BB rule], and each enemy template has a loot table. Equipment of the player's own fallen MAY be recovered on victory.

## 9.18 Combat Suspend (NEW, Android)

- After every completed action, the engine MUST write a combat snapshot (CombatState + RNG stream states) to `user://suspend/`.
- On relaunch, an in-progress battle is resumed. This isn't a player save, and it can't be reloaded to undo a turn (it's overwritten each action). This preserves BB's no-save-scumming feel.

---

# PART X — ENEMY AI

## 10.0 Fairness

The AI uses the same rules as the player: AP, fatigue, terrain, range, LOS, morale, equipment and effects. It MUST NOT have hidden information beyond what BB's AI uses [VERIFY]. The default is that it sees what its team can see.

## 10.1 Architecture

**Utility-based scoring:**

1. Generate candidate actions: move+attack combinations, skills, wait, defend, retreat.
2. Score them with weighted considerations (expected damage, kill chance, risk of free attacks, ZoC, height, formation, fatigue, morale).
3. Pick the highest score, with small randomness per profile.

Behavior profiles are **data** (weight sets): opportunist (bandits), berserker (raiders), coordinated (corsairs), zealot (cult), web-hunter (Gagamba), ambusher (Alupihan), devourer (Busaw), brute (Kapre), serpent (Bakunawa spawn), pack-hunter (Sigbin), line infantry (factions), pike-and-shot (Castilians).

## 10.2 Performance Budget (NEW)

- AI evaluation MUST be time-sliced across frames (≤8 ms per frame on the target device) so the UI stays responsive.
- Candidate generation is pruned to reachable hexes within threat range.
- The headless simulator (26.3) runs the same AI.

---

# PART XI — ECONOMY

- **Ledger:** every gold change is recorded with day, category and amount. The UI shows daily upkeep and income for the last 7 and 30 days.
- **Wages:** paid daily. If funds are short, the unpaid days feed economic hardship (7.0a), and prolonged hardship raises desertion risk. Thresholds are PENDING (D-26).
- **Provisions:** eaten daily by headcount. Food types MAY have different shelf lives (BB) [D-15]. Running short feeds economic hardship (7.0a). Food types MUST NOT add mood or morale effects.
- **Trade:** prices depend on settlement type, faction relation, conditions, supply and demand, and how much the player has recently bought or sold there. Trade goods are bought cheap where produced and sold where scarce (e.g. salt, cloth, porcelain, spices, gold, beeswax, abaca [VERIFY]).
- **Repair:** tools are consumed to repair over days while camping or travelling. Settlements offer paid instant repair.
- **Medicine:** speeds injury healing (BB). Temple or healer services sell treatment.

---

# PART XII — SETTLEMENTS

## 12.0 Settlement Model

Each settlement has:

- id
- name
- faction
- type
- size
- region
- position
- market
- recruit pool
- services
- conditions
- active contracts
- local events

**Types:** village, coastal village, fishing village, highland village, trading port, fortified town, faction capital, Castilian outpost.

**Services by type:** market, recruits, gathering place (rumors and some recruits), healer, smith or armorer, contract giver, harbor (sea passage), temple or mosque (healing / events).

**Conditions** (timed): prosperous, poor, raided, besieged, occupied, trade disrupted, unrest, epidemic, festival. Conditions modify prices, stock, recruits and contracts.

---

# PART XIII — CONTRACTS

- Contracts are generated from the settlement, faction, conditions, nearby threats, locations, active wars and active crisis.
- **Types:** hunt a party, clear a location, defend a settlement, escort a caravan, recover an item, investigate, destroy a camp, hunt a creature, deliver, war contracts, crisis contracts.
- Contracts are data-defined **multi-step state machines** (BB contracts have stages and twists). Each step has an objective, a spawn rule, text, and success and failure transitions.
- **Negotiation:** BB-style trade-off of advance pay vs completion pay; pushing too hard can end talks [VERIFY].
- **Resolution:** payment, renown, faction relations, events and a ledger entry. Failure costs relations and renown.

---

# PART XIV — EVENTS AND ENCOUNTERS

- Events are data-driven: id, trigger context (travel, settlement, camp, post-battle, recruitment, contract, location), conditions, weight, cooldown, text, choices, and effects (typed effect list).
- Events MAY reference warriors by role (e.g. "a warrior with the *fisher* background"). Character-specific events are a major source of emergent story.
- Events MUST NOT be hardcoded into UI. A single event screen renders any event.
- **Encounter generation** considers region, biome, day, territory, crisis state, company strength and contract context.

---

# PART XV — CHARACTER PROGRESSION

- XP comes from combat (kills split among participants [VERIFY]) and some events.
- Level-ups give attribute choices (7.2) and perk points.
- **Equipment MUST stay the dominant progression lever.** Character scaling MUST NOT make gear irrelevant.
- The character screen shows background, level, XP, attributes with stars, traits, perks, injuries, gear, HP, fatigue and morale. It's readable on a phone (24.1).

---

# PART XVI — RENOWN AND RELATIONS

- **Renown** (company-wide): unlocks better contracts and pay, and affects recruit willingness. Ranked tiers [VERIFY BB names; use original names].
- **Faction relations** are a per-faction score, separate from renown. They're affected by contracts, attacks on parties, supporting enemies, breaking contracts and crisis choices.

---

# PART XVII — WORLD SIMULATION

- **Roaming parties:** patrols, armies, caravans, hostiles, mercenaries and crisis forces. Each has an id, owner, composition (as a template plus strength, not full combatants until battle), position, behavior, destination and hostility.
- **Simulation level of detail:** parties near the player move continuously. Distant parties update at the weekly strategic tick, and their battles are auto-resolved by comparing strength.
- **Islands:** land parties can't cross water, except through scripted sea-lane movement (fleets/crisis landings).

---

# PART XVIII — SUPERNATURAL CONTENT

The world is primarily human and political. Supernatural encounters are rare, mostly found in wilderness, special locations, night travel, creature contracts and the Devouring Moon crisis. The game MUST NOT become a monster-hunting game.

---

# PART XIX — USER INTERFACE

## 19.0 Direction

Information density close to BB, with an original look. The UI is functional, consistent and readable on a phone. There are no oversized "mobile game" buttons and no decorative filler screens.

## 19.1–19.5 Screens

- **Main menu:** New Campaign, Continue, Load, Settings, Credits, Exit (desktop).
- **New campaign:** origin, seed (editable), difficulty (economy, combat), ironman toggle [D-04].
- **Overworld HUD:** funds, provisions, day and time, speed controls, renown, ambition, notifications.
- **Company:** roster, formation, character sheet, stash, ledger, Fallen ledger.
- **Combat HUD:** turn order bar, selected unit panel (HP, head and body armor, fatigue, morale, AP), skill bar, combat log, end turn, wait, retreat.
- **Settlement:** services as tabs.

## 19.6 Touch Interaction Rules (NEW)

- **Tap:** select. **Tap a destination or target:** shows a *preview* (path AP cost, hit % and expected damage). **Tap again:** confirm. Mis-taps never commit actions.
- **Long-press anything:** shows a tooltip with the full breakdown. This replaces BB's hover tooltips, and every hover tooltip in BB's design needs a long-press equivalent.
- Minimum touch target is **48 dp**. Drag to pan, pinch to zoom, two-finger tap to cancel.
- Inventory: tap an item then tap a slot (primary); drag and drop is secondary.
- The game MUST be fully playable without mouse or keyboard. Desktop adds hover and hotkeys.

---

# PART XX — ART AND AUDIO

## 20.0 Style

Dark fantasy, hand-painted, isometric-inspired, historically grounded, readable at phone resolution. Factions MUST be distinguishable at a glance (silhouette, palette, shield shape, tattoos).

## 20.1 Character Art: Layered Paper-Doll (CHANGED)

Characters are composed at runtime from layers: body, head, hair and beard, tattoos, body armor, helmet, main-hand weapon, off-hand/shield.

Combat-roster body sets are **male only** (D-21). Every body MUST share the same outline, rig dimensions and attachment points, so every armor, helmet, weapon and shield layer fits every body. Female figures are only needed for non-combat art (events, settlements), if and when those are scoped.

Motion is **tweened**: bob or step on move, a lunge on attack, a shake and flash on hit, and a topple plus corpse sprite on death. There's a small set of shared effects (slash, pierce, blunt, shot, blood, spark).

This matches BB's approach and avoids per-weapon frame animation. Creatures get bespoke layered rigs.

## 20.2–20.3 Assets

- Required environment sets: coast, grassland, forest, highland, marsh and mangrove, rice terrace, settlement, ruins, roads, rivers, battle obstacles, plus special locations.
- Naming convention (D-22): stable lowercase snake_case `category_subject_variant_NN.png` with **no `_vNN` version suffix** (e.g. `armor_castilian_morion_01.png`, `body_male_01.png`, `weapon_kampilan_01.png`). The filename (without extension) is the art id that game data references. Repainting an asset keeps its filename, and git holds revision history. Organized by faction, unit, enemy, creature, weapon, armor, environment, UI, effects.
- No visual assets are embedded in code. All art references come from data IDs.

## 20.4 Audio

Overworld and settlement ambience, exploration and combat music, weapon impacts, movement, creature sounds, UI, victory and defeat, and event stingers. Music SHOULD draw on regional instruments, e.g. kulintang (south), gangsa (Cordillera), kudyapi [VERIFY regional attribution]. All audio is original or licensed.

---

# PART XXI — TECHNICAL ARCHITECTURE

## 21.0 Principles

- Use a stable Godot 4.x release, pinned in `documentation/architecture.md`. Upgrades are deliberate and only happen between milestones.
- **Three layers:**
  - **Rules:** pure GDScript `RefCounted` classes with no Nodes. These are testable headless.
  - **State:** plain data objects that can be serialized.
  - **Presentation:** Nodes and scenes that read state and send commands.
- The presentation layer MUST NOT mutate state directly. It issues commands (e.g. `MoveCommand`, `AttackCommand`) to the rules layer. That gives undo-free determinism, replays for debugging, and AI and player parity.
- There are no external frameworks except the test framework (GdUnit4).

## 21.1 Project Structure (revised)

```text
res://
├── project.godot
├── assets/            # art/audio by category (20.3)
├── data/              # static definitions (.tres) — Part XXII
│   ├── factions/ units/ enemies/ creatures/ weapons/ armor/ shields/ items/
│   ├── backgrounds/ traits/ perks/ injuries/ status_effects/
│   ├── contracts/ events/ ambitions/ crises/ origins/ company/
│   ├── settlements/ biomes/ terrain/ ai_profiles/ loot_tables/
│   └── _sources.md    # research citations (3.1)
├── scenes/            # presentation only
│   ├── main/ menus/ overworld/ combat/ settlement/ company/ shared_ui/
├── src/
│   ├── autoload/
│   │   ├── app.gd                 # app state, scene transitions, settings
│   │   ├── registry.gd            # loads & indexes all static definitions
│   │   ├── campaign.gd            # holds active CampaignState, exposes services
│   │   ├── save_service.gd        # save/load/versioning/backup/suspend
│   │   ├── signal_bus.gd          # global signals only (no logic)
│   │   └── audio.gd
│   ├── core/          # rng_streams.gd, campaign_clock.gd, commands/, ids.gd, log.gd
│   ├── hex/           # hex_coord.gd, hex_grid.gd, hex_pathfinder.gd, hex_los.gd
│   ├── combat/
│   │   ├── state/     # combat_state.gd, combatant.gd
│   │   ├── rules/     # hit_chance.gd, damage.gd, armor.gd, fatigue.gd, morale.gd,
│   │   │              # zoc.gd, surround.gd, injuries.gd, status_effects.gd
│   │   ├── resolver/  # attack_resolver.gd, action_validator.gd, turn_order.gd
│   │   ├── setup/     # battle_builder.gd, battlefield_generator.gd, writeback.gd
│   │   └── ai/        # ai_controller.gd, candidate_gen.gd, utility_scorer.gd
│   ├── characters/    # warrior_record.gd, generator.gd, leveling.gd, perks.gd, traits.gd
│   ├── items/         # item_instance.gd, inventory_service.gd, repair.gd, loot.gd
│   ├── campaign/      # campaign_state.gd, company.gd, economy.gd, ledger.gd,
│   │                  # factions.gd, settlements.gd, contracts.gd, story_events.gd,
│   │                  # ambitions.gd, crises.gd, renown.gd, parties.gd, encounters.gd
│   └── world/         # world_generator.gd (+ island/terrain/river/settlement/road/
│                      # territory/port/location passes), navigation.gd, travel.gd
├── tests/             # GdUnit4: unit/ combat/ world/ campaign/ save/ sim/
└── documentation/
    ├── architecture.md  combat_rules.md  mechanics_reference.md  data_schema.md
    ├── save_format.md  decisions.md  implementation_status.md  known_issues.md
```

**Changes from v1, with reasons:**

- v1 had about 21 one-class "managers" in `combat/`. They're regrouped into **state / rules / resolver / setup / ai**, so ownership is clear and there are fewer cross-references.
- `EventManager` → `story_events.gd` (a campaign service, not an autoload) and `event_bus` → `SignalBus`, which ends the naming collision.
- `DataManager` → `Registry`.
- Autoloads are kept thin. Campaign services hang off `CampaignState` rather than being separate globals, which avoids hidden coupling and keeps save/load simple.

## 21.2 Dependency Rules

`core` ← `hex` ← `combat/rules` ← `combat/resolver` ← `combat/ai`. `characters` and `items` ← `combat/setup`. `campaign` → `combat/setup` (to start battles) and `combat/setup/writeback`. `scenes/*` → everything, and nothing imports from `scenes/`.

CI MUST check that no file under `src/` references `scenes/` or uses `get_node`.

## 21.3 Randomness and Determinism

- `RngStreams` holds independent seeded `RandomNumberGenerator`s: `worldgen`, `campaign`, `encounters`, `loot`, `combat`, `ai`, `events`, `names`. Each is seeded from the campaign seed plus the stream name.
- Stream states are saved. Calling `randf()` or `randi()` directly outside `RngStreams` is a lint error.

---

# PART XXII — DATA-DRIVEN DESIGN

- **Static definitions** are typed Godot `Resource` scripts saved as `.tres`, with an editor-friendly format and validation.
- **Runtime state** is plain classes with `to_dict()`/`from_dict()`.
- **Saves** are JSON (versioned).
- Every definition has a stable string id (`weapon.kampilan_basic`), and ids are never reused.
- `Registry` validates every reference at load: a missing id is a hard error in debug builds.

**Required definition types:**

- faction, settlement template, region, biome, terrain type
- world party template, enemy unit, creature
- background, trait, perk, injury, status effect
- weapon, armor, shield, item, loot table, AI profile
- contract template, event, ambition, crisis, origin
- combat encounter template

`documentation/data_schema.md` MUST list every field with its type, range and meaning.

---

# PART XXIII — SAVE SYSTEM

- **Saved:** campaign id, seed, RNG stream states, clock, the world (store the seed *plus* deltas rather than regenerating, and include generated data if generation isn't stable across versions), settlements, factions and relations, wars, crisis state, parties, company (funds, ledger, stash, provisions, tools, medicine), warriors, the Fallen ledger, contracts, event history and cooldowns, ambitions, renown, and locations explored or cleared.
- **Features:** new / save / load, multiple slots, a schema `version` field plus a migration chain, atomic writes (write a temp file, then rename), the last 3 backups per slot, checksum validation, and corrupt-save recovery from a backup.
- **Ironman mode [D-04]:** a single autosaving slot with no manual load. Non-ironman allows manual saves on the overworld only, as in BB, where saving during combat isn't allowed. Combat suspend (9.18) applies in both modes.
- **Storage:** `user://`. No network is used.

---

# PART XXIV — ANDROID

## 24.1 Targets

- **Landscape only.** The minimum supported device and screen size SHOULD be ~6.1″, 1080p-class. Tablets are fully supported.
- Minimum Android version and RAM floor: [D-15]. Default: Android 8+ and 3 GB RAM. Pin the test devices (one low-end, one mid-range, one tablet).
- Performance targets: 60 fps on the overworld and in combat on the mid-range device, never below 30 fps on the low-end device, an AI turn in under 1.5 s per unit, and a save in under 500 ms.

## 24.2 Platform Behavior

- Handle pause and resume, and suspend combat (9.18).
- The back button maps to close panel, then a menu prompt.
- Respect display cutouts and safe areas.
- No network permission is needed. Request none.

## 24.3 Performance Rules

- Batch hex rendering (TileMapLayer or a custom MultiMesh), not one node per hex.
- Pool combatant scenes.
- No per-frame rule evaluation.
- Texture atlases and compressed textures (ETC2/ASTC).
- Profile on a device at every milestone.

---

# PART XXV — ROADMAP

## 25.0 Honest Scope Statement

Battle Brothers was made by a small professional studio over several years, and it then grew through four DLCs. This specification describes a game of similar scope, plus mobile adaptation and a new setting.

With a solo director directing AI coding tools around a day job, the risks in order are:

1. **Art production:** the most likely bottleneck by far.
2. **Combat balance,** which needs extensive simulation and play.
3. **Content volume:** events, contracts, items.
4. **Mobile UI density.**

Code is not the main risk. Plan for the **MVP slice** below to be the first real goal, and treat everything beyond it as conditional on the MVP being fun.

## 25.1 MVP Vertical Slice (first real target)

One island, two factions (Castilian Expedition + Tagalog polity), one human hostile (Bandits), one creature (Sigbin), ~25 items, 10 backgrounds, ~20 perks, 6 contract types, 30 events, 1 origin, no crisis, placeholder art plus ~5 finished units to prove the art pipeline.

**Exit test:** a 30-day campaign is fun to play on a phone, and saves and loads cleanly.

## 25.2 Phases

Each phase MUST end with passing tests, an updated `implementation_status.md`, and an on-device build.

| Phase | Goal | Key deliverables | Acceptance (summary) |
|---|---|---|---|
| **0 — Foundation** | Skeleton | Project, Android export, autoloads, Registry + validation, RngStreams, SaveService (atomic + versioned), GdUnit4 headless in CI, docs | Launches on Android; definitions load and validate; round-trip save of dummy state; CI green |
| **0.5 — Mechanics research** | Evidence | `mechanics_reference.md` with every rule tagged VERIFIED (source) or PROPOSED | Every formula used in Phase 1 has a tag |
| **1 — Hex combat prototype** | Core fight | Hex lib, pathfinding, LOS, ZoC, surround, initiative, AP, fatigue, morale, head/body, armor, injuries (temporary), status effects, AttackResolver, utility AI, retreat, combat suspend, **minimal item defs (8 weapons, 4 armors, 2 shields)**, placeholder paper-doll | Two teams of 6–12 fight to resolution; all rules covered by unit tests; same seed gives identical replay; 1,000 headless sims with no deadlock |
| **2 — Characters & equipment** | Persistence | Warrior records, generator, backgrounds, traits, XP and levels, perks, permanent injuries, death and Fallen ledger, full inventory, bag slots, named items, writeback | Gear changes outcomes measurably in sims; injuries persist; the dead never return |
| **3 — Company** | Management | Roster, formation, recruit, dismiss, stash, ledger, wages, provisions, repair, medicine, ambitions, economic hardship and desertion (7.0a) | 60-day headless economy sim runs; hardship accumulates and recovers with pay and food; desertion triggers only under prolonged hardship; deserter equipment follows the difficulty parameter |
| **4 — Overworld** | World | Island generation + validation, roads, ports and sea passage, travel, day/night, roaming parties with LOD, encounters | 500 seeds generate valid worlds; travel state survives save/load |
| **5 — Settlements & contracts** | Activity | Services, markets, conditions, contract state machines, negotiation, renown | Accept → complete → paid, end to end; failures cost relations |
| **— MVP exit test (25.1) —** | | | **Go / no-go gate** |
| **6 — Factions & world sim** | Politics | All 5 factions, relations, wars, patrols, territory changes | Wars start and end without the player; relations gate access |
| **7 — Hostiles** | Threats | Remaining 3 human groups + 5 creatures with unique mechanics | Each creature mechanic has tests; spawn rules respect region and day |
| **8 — Campaign content** | Story | Events, crises (3), legendary locations, origins | Crisis runs start to finish in a headless sim |
| **9 — Art, audio, UI polish** | Presentation | Final art, effects, music, SFX, UI pass | Usability test on a phone with 3 non-developers |
| **10 — Release** | Ship | Device matrix, profiling, save stress, balance, QA, store assets (no BB names) | Installs and runs offline; no critical blockers |

## 25.3 Dependency Map

```
0 ─► 0.5 ─► 1 ─► 2 ─► 3 ─┐
                 │       ├─► 5 ─► [MVP gate] ─► 6 ─► 7 ─► 8 ─► 9 ─► 10
                 └─► 4 ──┘
Art pipeline proof (paper-doll rig + 5 units) runs in parallel from Phase 1.
```

---

# PART XXVI — TESTING

- **Framework:** GdUnit4, run headless (`godot --headless`) in CI on every push.
- **Unit tests:** hex math, pathfinding, LOS, ZoC, AP, fatigue, hit chance (including clamps and each modifier), damage and armor, morale transitions, economic hardship and desertion (7.0a), XP and leveling, inventory operations, economy, contract rewards, RNG stream isolation.
- **Integration tests:** battle build → resolve → writeback; recruit, dismiss and trade; contract complete and fail; worldgen validation; save/load round-trip of a full campaign (deep-equal check).
- **Simulation tests:** a headless battle harness that runs N battles per matchup and reports win rate, average turns, deadlocks, per-weapon damage share and AI stalls. Imbalance thresholds are logged to `known_issues.md`.
- **Save integrity tests:** mid-campaign, post-battle, after death, inventory, parties, contracts, version migration, corrupt-file recovery, suspend and resume.

---

# PART XXVII — EXPANSION ARCHITECTURE

New regions, factions, enemies, creatures, items, contracts, events, backgrounds, perks, origins and crises are added as **data** plus small, isolated rule hooks. There are no separate gameplay engines.

---

# PART XXVIII — RULES FOR CLAUDE CODE

1. **Don't change the game concept.** It's a BB-style mercenary company game.
2. **Hex grid only.** Genuine axial hexes.
3. **Don't simplify combat.** Research first (Phase 0.5). Where the evidence is missing, tag the rule PROPOSED, document it in `decisions.md`, and keep going. Don't block.
4. **Rules are independent of presentation.** No Nodes in `src/` rules or state (21.2 is enforced by CI).
5. **Data-driven content.** No content hardcoded in scenes or rule classes.
6. **Build incrementally.** One phase at a time, and every phase ends green on device.
7. **No placeholder completion.** A screen isn't a feature. Inventory moves items, contracts track state, saves restore state.
8. **Preserve campaign integrity.** All persistent state round-trips through save.
9. **Android first.** Touch, performance and lifecycle are considered in every task.
10. **Document decisions.** Keep `decisions.md`, `implementation_status.md` and `known_issues.md` current.
11. **No unapproved systems.** If something is undefined, use Appendix A's default and log it. If there's no default, ask.
12. **No fake completion.** A feature is "done" only when it's implemented, tested and verified on device. Status reports MUST list what is *not* done.
13. **Cultural integrity (3.1).** Don't invent historical claims. Placeholder names are clearly marked `PH_`.
14. **Determinism.** All randomness goes through `RngStreams`.

---

# PART XXIX — FIRST ASSIGNMENT: ANALYZE BEFORE BUILDING

Deliver these as files in `documentation/` and review them before writing game code:

- **A. Architecture review** of Part XXI: missing or unnecessary modules, dependency risks, data ownership, scene boundaries, autoload scope.
- **B. `mechanics_reference.md`:** BB rules for every area in Part IX plus travel, progression, economy, contracts and AI. Tag each rule **VERIFIED** (with source; community wikis are acceptable but cite them) or **PROPOSED**. Confirm the Part II baseline table. Don't invent numbers silently.
- **C. `data_schema.md`:** every definition and runtime type in Part XXII.
- **D. `combat_rules.md`:** the technical design of the combat pipeline (9.x), command model, AI scoring and suspend format.
- **E. Dependency map:** confirm or revise 25.3.
- **F. Risk register:** technical, performance, Android, procedural generation, save integrity, combat complexity and content volume, each with a mitigation.
- **G. Task breakdown** for Phases 0–1: per task, the objective, files, dependencies, expected behavior, acceptance criteria and tests.

Then start Phase 0.

---

# PART XXX — FINAL ACCEPTANCE STANDARD

The player can:

1. start a campaign (origin, seed, difficulty, ironman)
2. explore a procedural archipelago by land and sea
3. meet factions, hostiles and rare horrors
4. recruit, equip, formate, pay and feed individual warriors
5. take, negotiate and complete contracts
6. fight deep hex battles on a phone
7. develop warriors through attributes, perks and gear
8. suffer injuries and permanent loss
9. shape relations amid wars the world wages without them
10. pursue ambitions and survive a late-game crisis
11. save and resume offline, including after the OS kills the app mid-battle

**Five factions** (working names): Highland Clans, Tagalog Polities, Southern Sultanate, Castilian Expedition, Visayan Island Confederation.

**Hostiles:** Bandits, Blood-Feud Raiders, Wokou Corsairs, Cult of the Devouring Moon. Creatures: Alupihan, Gagamba [D-13], Busaw, Kapre, Bakunawa spawn, Sigbin.

**The Last War Band = Battle Brothers-style gameplay in a fictionalized Philippine-inspired archipelago, c. 1565–1575.**

---

# APPENDIX A — DECISION REGISTER

Use the recommended default as a **working assumption** until the director decides. A recommended default is **not an approval**: only rows marked DECIDED are decided. Record decisions in `documentation/decisions.md`.

| ID | Decision | Recommended default | Why |
|---|---|---|---|
| D-01 | Title spelling: "The Last War Band" vs "The Last Warband" | **The Last Warband** (one word, the standard English form). Run a trademark/store search before locking it. | The user brief and the v1 doc disagree; it's needed for store, files and logo. |
| D-02 | Era | c. 1565–1575 | See revision note 6. |
| D-03 | BB baseline | Part II table | Makes "faithful" testable. |
| D-04 | Save model | Ironman on by default (toggleable); manual saves on the overworld only when it's off | BB experience plus player choice. |
| D-05 | Roster / deployed cap | 20 / 12 | Matches the BB base game [VERIFY] and keeps phone battles readable. |
| D-06 | Crisis start day | ~day 120 (data-tunable) | Gives an early and mid game first. |
| D-07 | Launch origin | "Remnants": 4 veterans, low gold, a small debt | Teaches the loop with stakes. |
| D-08 | Mood system | **DECIDED (director): individual campaign mood deferred; no company morale.** Economic hardship and desertion only (7.0a). Combat morale (9.14) unchanged. | Keeps the economic consequences without a morale or happiness system. |
| D-09 | Crafting, retinue | Post-1.0 | DLC-era systems; scope control. |
| D-10 | Accessory slot | Include (amulets, charms, *anting-anting*) | Fits the setting well; cheap to add. |
| D-11 | Faction self-names | Commission research and pick in-world endonyms; keep exonyms as Castilian dialogue only | Avoids colonial labels as primary identity. |
| D-12 | Hostile group reframes | Accept (Part V) | Avoids ethnic and anti-colonial stereotyping. |
| D-13 | Web-control creature | Add **Gagamba** (giant spider); Alupihan becomes a centipede | Fixes the translation error and keeps the role. |
| D-14 | Character art method | Layered paper-doll + tweens | BB-faithful; makes the art budget feasible. |
| D-15 | Device floor / food types | Android 8+, 3 GB RAM; food types post-MVP | Needs a test-device purchase decision. |
| D-16 | Currency | Display "gold". Flavor MAY reference gold *piloncitos* [VERIFY] | One currency, no exchange system. |
| D-17 | Difficulty options | Separate economy and combat difficulty, as in BB | Familiar to the audience. |
| D-18 | Localization | English at 1.0, with string tables from day one; Filipino as the first additional language | Cheap if planned early. |
| D-19 | Store positioning | Never reference BB by name | Trademark/IP caution. |
| D-20 | Sea events | 1 roll per voyage, from a small event pool | Makes sea travel matter without a naval system. |
| D-21 | Combat roster sex | **DECIDED (director, v2.1): male warriors only.** Male body sets only for the combat roster; the shared rig and equipment compatibility are kept; no gender-based stat modifiers. Female characters MAY appear in non-combat roles. | Director decision; supersedes any earlier note or approval. |
| D-22 | Art filenames | **DECIDED (director, v2.1): no version suffix.** Stable lowercase snake_case filenames referenced by data; git holds history. | A repaint must not require a data change. |
| D-23 | Company morale sets starting combat morale | **REJECTED (director).** No company morale exists. Each warrior keeps the individual combat morale rules. | — |
| D-24 | Ambition morale-related reward | **OPEN.** No approved default. A temporary starting-morale bonus is a candidate; don't implement it until its interaction with 9.14 is specified. Until then, ambitions grant renown only. | Avoids introducing a new system through the back door. |
| D-25 | Deserter equipment | **DECIDED (director):** BB difficulty-based. Default: equipment returns to the stash. A harder difficulty MAY let deserters take it (data parameter). | Director checked BB's behaviour. |
| D-26 | Hardship and desertion tuning | **DEFERRED to balancing.** All values PENDING and data-driven (7.0a table). | No arbitrary final values. |
| D-27 | Ritual-specialist recruit background | **OPEN, pending research.** Candidate approach: region-specific backgrounds (e.g. Visayan *asog*, Tagalog *bayog*/*bayoguin*), each with its own sources, recruit regions and text. Requires Filipino reader review (3.1.6). | Historical accuracy; avoids a generic or male-default "babaylan". |

---

# APPENDIX B — RESEARCH CHECKLIST (all [VERIFY] items, consolidated)

**BB mechanics:**

- AP per turn
- hit-chance clamps
- head-hit base %
- surround bonus
- fatigue recovery
- level-up roll ranges and perk cap
- injury thresholds
- loot drop rule
- stash size
- deployment cap
- economic hardship levels, accumulation and recovery rates, desertion check timing and probability (7.0a; PENDING design balancing, BB values for reference only)
- contract negotiation
- XP split
- renown tiers
- AI information access
- difficulty scaling
- map size
- DLC attribution table

**Setting:**

- Cordillera archery
- Tagalog archery
- Southern armor materials
- Busaw origin group
- *timawa*/*maharlika* usage by region
- trade goods list
- piloncitos
- musical instrument regions
- slinger presence
- faction endonyms
- ritual-specialist terminology by region: *babaylan*/*baylan*, *asog* (Visayas), *catalonan*, *bayog*/*bayoguin* (Tagalog), and male practitioners' roles (D-27)

Each item resolved goes into `mechanics_reference.md` or `data/_sources.md` with its citation.
