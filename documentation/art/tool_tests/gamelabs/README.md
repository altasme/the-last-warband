# Tool test: Gamelabs Studio (2026-12-15)

**Question:** can Gamelabs (gamelabstudio.co, API) do the one-change edit our layer method needs?

**Test:** one API call, `POST /v1/generate/image`, multipart, seed `images=t5_bald.png`,
`2d=true`, 768 × 1024, plain green background kept (no `transparent_bg`). Cost: **1 credit**
(free trial). Prompt: dress the same bald base man in a Castilian arquebusier outfit, change
nothing else. Result in ~20 s: `g1_doublet_source.png`.

**Result: PASS.**
- The man did not move: head, fists and feet sit on the base body. Extractor fit: offset 1,0, scale 0.99.
- `extract_additive.py` produced a clean armour layer and tint mask on the first try.
- The layer mixes with the fal-made cabasset, morion, arquebus, sword and shield, and holds at
  zoom 0.75 / 1.0 / 1.5, facing right and mirrored (`check_gamelabs_test.png`).
- Style matches the fal pieces.
- It painted its own design (leather jerkin over striped red sleeves, not the long buff coat), so it
  is kept as a test layer, `armor_body_castilian_doublet_test`, not as a replacement.

**API notes (not in their docs):**
- Download: `GET /v1/jobs/{job_id}/artifacts/0` returns the PNG. (`/v1/assets/{id}/download` needs a numeric asset id.)
- Auth header `X-API-Key` (saved as a network secret for api.gamelabstudio.co; never in the repo).
- No balance endpoint found.
