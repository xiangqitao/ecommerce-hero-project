---
name: generate-ecommerce-hero
description: Generate reusable Chinese ecommerce square hero images from one product model's multiple white-background photos while preserving a fixed left selling-point panel and fixed bottom price-benefit strip. Use when Codex needs to create or update main listing images in the MSI dark-tech template, integrate the bundled 魔龙姬 IP character with the product, prevent invented product features such as RGB chassis lighting, or deterministically composite generated product atmosphere plates with the locked promotional overlays.
---

# Generate Ecommerce Hero

Create a 1254×1254 ecommerce hero in two stages: generate only the product/IP atmosphere plate, then apply the locked overlays with the bundled script. Never ask the image model to redraw locked text.

## Inputs

Require one folder containing at least three clean white-background images of the same model:

- open front or three-quarter view;
- rear/A-cover view;
- side, port, or alternate angle.

Use additional product-detail pages only to verify physical features. Do not infer RGB strips, ports, logos, vents, screen size, accessories, or specifications that are not visible or documented.

## Workflow

1. Inspect all product images and `assets/master-reference.jpg`.
2. Read `references/generation-spec.md` before prompting image generation.
3. Select the clearest hero angle. Use additional angles as identity and geometry references.
4. Use the built-in image generation tool to create a square **background plate only**:
   - product and 魔龙姬 IP interaction;
   - dark premium showroom, pedestal, airflow, and controlled neon atmosphere;
   - no selling-point panel, price, promotion, gift card, text, or badges;
   - reserve the left 37% and bottom 19% as low-detail safe zones;
   - keep the product and IP in the upper-right composition;
   - preserve a matte black/dark-gray chassis unless the input proves otherwise;
   - never attach RGB lighting to the laptop.
5. Inspect the plate at full size. Reject and regenerate if product geometry, IP identity, safe zones, or physical features drift.
6. Save the approved plate in the project.
7. Run:

   ```powershell
   python scripts/composite_template.py --plate <plate.png> --out <final.png>
   ```

8. Inspect the final image at full size and at a 160×160 thumbnail.
9. Deliver both the background plate and the final composited PNG.

## Locked Assets

- `assets/left-selling-overlay.png`: preserve pixel-for-pixel.
- `assets/bottom-benefit-overlay.png`: preserve pixel-for-pixel.
- `assets/ip-character-sheet.png`: canonical 魔龙姬 identity reference.
- `assets/master-reference.jpg`: target composition and visual balance.
- `assets/template-layout.json`: canvas and overlay coordinates.

Do not edit, regenerate, translate, restyle, or recolor the locked overlays unless the user explicitly requests a template update.

## IP Rules

Preserve long vivid red high ponytail, black-red dragon horns, red eyes, navy/black/purple combat outfit, thigh straps, tall boots, and black-gold-red spear. Use one character only. Create believable interaction by presenting toward the product, standing behind the pedestal, lightly touching a safe product edge, or sitting beside the pedestal. Never cover the product logo, key product structure, locked overlay safe zones, or bottom strip.

## Validation

Reject the output if any condition fails:

- left and bottom overlays differ from their bundled assets;
- any text is regenerated, misspelled, or obscured;
- product has unsupported RGB lighting or invented hardware;
- product is duplicated, warped, or mixed with another model;
- IP clothing, hair, horns, weapon, or anatomy drifts materially;
- character blocks the product;
- left or bottom safe zone contains distracting generated detail;
- final output is not 1254×1254.

