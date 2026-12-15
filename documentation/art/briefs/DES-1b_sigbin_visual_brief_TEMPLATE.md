# DES-1b Visual Brief: Sigbin (creature)

**For:** Design (fills this in) → **Art** (paints from it)
**Template by:** Lead Art · 2026-12-15 · follows design handoff §10.2
**Return as:** a copy of this file named `DES-1b_sigbin_visual_brief.md` in this folder, or paste it into a design doc and link it here.
**Covers:** spec §5.2 (Sigbin: "Visayan night creature, walks backwards, drinks from shadows"; role: fast pack hunters that flank isolated units, with a night-only bonus, and slip away when wounded). Art handoff §5 (creature rigs).

---

## How to fill this in

- **Mark every fact** with one of:
  - `SOURCED`: give the source in §7 and cite it inline, e.g. `[S1 p.45]`.
  - `[VERIFY]`: believed true but not yet checked.
  - `PH`: placeholder. Art may paint it, but it will be repainted once confirmed.
- **Folklore varies by place.** Say which tellings you follow, and where they come from. Where accounts disagree, pick one for the game and note the others.
- **Blank is fine.** Art never invents folklore details: anything blank stays `PH`.
- **Sketches are welcome,** especially for the body shape and the "walks backwards" pose.

### Fixed by the art system (design doesn't need to decide these)

- **Its own rig, not the human body.** Canvas **256 × 256**, pivot **(128, 232)** (where it stands), facing right; the engine mirrors it for left.
- **It's built from separate parts the engine moves:** `body`, `head`, `jaw`, `tail`, `legs_front`, `legs_back` (art handoff §5). Engineering can add or drop parts if your description needs it (e.g. no tail, or ears that move); flag it in §3.
- **The engine animates it** with tweens: idle breathing, lunge, recoil, hit-shake, death topple, flee. Describe *how* it should move (§4); art paints still parts.
- **No glow, shadows or text** in the art; the engine adds those effects. **No gore beyond the game's blood decals** unless design says so.
- **It has to read at phone size:** about 60–80 px tall at minimum zoom.

---

## 0. What this brief unlocks

| Art | Milestone | Waiting on |
|---|---|---|
| **Sigbin** creature rig (6 parts + rig JSON), an MVP unit | A2 | §1–§5 |
| Pack variants, if any (young, alpha) | A2/A1+ | §2 |
| Trophy or loot item + icon, if the Sigbin drops one | A2 | §6 |
| Sigbin lair or encounter marker (overworld) | A4 | §6 |

---

## 1. Identity and folklore basis

**In one line, what a player must feel when one appears:**

> _e.g. "…" (one sentence)_

**Which telling(s) of the Sigbin the game follows** (region, community, source):

> _…_

**Mood:** how dark, how uncanny, how animal vs supernatural? (The approved direction asks for darker, folklore-inspired creature designs.)

> _…_

**How it must differ at a glance** from an ordinary dog, a wolf, and the other creatures planned (Alupihan, Gagamba, Busaw, Kapre, Bakunawa spawn):

> _…_

---

## 2. Body (what it looks like)

| Question | Answer | Mark + source |
|---|---|---|
| Overall animal it resembles, if any (dog, goat, kangaroo-like, other?) | | |
| Size: shoulder height and body length, compared with a man (about 1.6 m) | | |
| Posture: on four legs, hind legs only, hunched? | | |
| Head: shape, ears (size, position), eyes (colour, size, number) | | |
| Mouth and teeth | | |
| Legs: length front vs back, feet (paws, hooves, claws) | | |
| Tail: present? length, shape, how it's held | | |
| Skin / fur / hide: texture and colour | | |
| Any special feature that must read at phone size | | |
| Pack variants: does a young one or a pack leader look different? | | |

**The 2–3 things that must read at minimum zoom:**

1. _…_
2. _…_
3. _…_

---

## 3. The signature traits (how to show them)

| Trait (spec §5.2) | How it should look on screen | Mark + source |
|---|---|---|
| **Walks backwards** | _e.g. moves with its rear toward the target? head lowered between the legs? Describe the pose art should paint._ | |
| **Drinks from shadows** | _visible in the creature's look? or only an event/attack effect (the engine draws effects)?_ | |
| **Night creature** | _anything that changes at night? (the engine already tints the scene)_ | |
| **Slips away when wounded** | _a fleeing pose or behaviour to show?_ | |

**Rig parts needed beyond the default six** (e.g. separate ears, a second jaw part) or parts it doesn't have: _…_

---

## 4. Movement and attacks (for the engine's tweens)

| Question | Answer |
|---|---|
| Idle: still and watchful, twitching, swaying? | |
| How it attacks: bite, claw, leap, ram? | |
| Hit reaction: shrink back, snarl? | |
| Death: collapse, dissolve? (the engine topples the composite; say if that's wrong for it) | |
| Sound cues (for audio later, optional) | |

---

## 5. Avoid

| Avoid | Why | Mark + source |
|---|---|---|
| _confusing it with the aswang or other creatures reserved for expansions_ | | |
| _a generic wolf or hellhound look_ | | |
| | | |

**Anything about the Sigbin that must NOT be shown** (beliefs held today, sensitivities in the communities where the tale is told): _…_

---

## 6. Loot and overworld (optional now)

| Question | Answer |
|---|---|
| Does a Sigbin drop a trophy or crafting item? (each one needs an item icon) | |
| What does its lair or encounter look like on the map? | |
| Map token idea | |

---

## 7. Sources

Cite by number inline. Suggested starting points, **not verified claims**:

| # | Source | Edition / page | What it supports |
|---|---|---|---|
| S1 | Maximo D. Ramos, *The Creatures of Philippine Lower Mythology* (1971) | | |
| S2 | Maximo D. Ramos, *Creatures of Midnight* (1967) | | |
| S3 | Regional folklore collections or recorded accounts (name the community and year) | | |
| S4 | | | |

---

## 8. Review

| Step | Who | Date | Notes |
|---|---|---|---|
| Brief drafted | Design | | |
| Checked against sources | Design | | |
| Reviewed by Filipino readers (spec §1, item 6), ideally from the regions where the Sigbin is told | | | |
| Accepted by art | Lead Art | | |

---

## Return checklist

- [ ] §1 identity, which telling, mood
- [ ] §2 body table, with size compared with a man, and the 2–3 phone-size cues
- [ ] §3 how "walks backwards" is shown (this decides the rig pose)
- [ ] §4 how it attacks and moves
- [ ] §5 avoid and "must not show"
- [ ] Every fact marked `SOURCED`, `[VERIFY]` or `PH`, and the sources in §7
