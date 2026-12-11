# Handoff Index: Lead Engineering → Design & Art

**From:** Lead Game Engineer / Programmer (Claude Code session, this repo)
**To:** Lead Game Design (separate chat) · Lead 2D Art & Animation (separate session)
**Spec of record:** `documentation/spec/THE_LAST_WAR_BAND_spec_v2.md` (cited below as "spec §x")
**Date:** 2026-12-11 · **Handoff version:** v2 (spec v2.2: director decisions D-08, D-21–D-23, D-25, D-26 applied; D-24, D-27 open)

| File | For | Purpose |
|---|---|---|
| [`design_handoff.md`](design_handoff.md) | Lead Game Design | What engineering needs from design, in what order, in what format |
| [`art_handoff.md`](art_handoff.md) | Lead 2D Art & Animation | Technical art contract: rig, canvases, pivots, naming, formats, MVP asset list |
| [`art_templates/`](art_templates/) | Art | Exact-size template PNGs (rig, hex tile, height skirt) plus a phone-scale check |
| [`../decisions.md`](../decisions.md) | Everyone | Engineering decisions (ENG-xx) that these handoffs depend on |

## How the three leads work together

```
          content list, stats, names, visual briefs
  DESIGN ───────────────────────────────────────────► ART
    │  ▲                                               │
    │  │ schema, validator errors,                     │ PNGs named by art id
    │  │ sim/balance reports                           │ (+ JSON sidecars)
    ▼  │                                               ▼
           ENGINEERING  (owns repo, schemas, rules, integration)
```

- **The director (the user) relays between sessions.** Nothing is "agreed" until it is in this repo.
- **Engineering owns:** rules and formulas (`mechanics_reference.md`), data schemas (`data_schema.md`), the import pipeline, ids, integration, and builds.
- **Design owns:** content values, names, text, setting research (`data/_sources.md`), balance targets, and recommendations on the open decisions (Appendix A).
- **Art owns:** all visual assets within the technical contract in `art_handoff.md`, and the faction visual style sheets.
- **Neither design nor art may add game systems** (spec §1.2, Rule 11). If you think a system is missing, raise a **Change Request** (format below); don't design around it.

## Change Request / Question format (all directions)

Add these to the end of your deliverable, or send them through the director:

```
CR-<lead>-<nn>  (e.g. CR-ART-03, CR-DES-07, Q-ENG-02)
Area:      <spec section or file>
Ask:       <one sentence>
Why:       <what breaks or is blocked without it>
Proposal:  <your suggested answer>
Blocking?: yes (which deliverable) / no
```

Engineering answers in `documentation/decisions.md` (as ENG-xx) or in the next handoff version.

## Branches (if your session has repo access)

- Engineering: `claude/inspiring-pascal-kgjjh6` (current), then per-phase branches.
- Design and art: work on your own branch; touch only your folders (below); the director merges.
  - Design writes to `documentation/design/` and `data_src/`
  - Art writes to `assets/` and `documentation/art/`
- If your session has **no** repo access, deliver files as fenced blocks labelled with their target path (see each handoff). The director commits them.
