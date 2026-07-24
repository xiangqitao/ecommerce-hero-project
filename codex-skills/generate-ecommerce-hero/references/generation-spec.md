# Background plate generation spec

Use this reference only for the image-generation stage.

## Image roles

- Product image 1: primary product identity and hero angle.
- Product images 2+: geometry, ports, lid, hinge, vent, and proportion references.
- `../assets/ip-character-sheet.png`: exact IP identity.
- `../assets/master-reference.jpg`: composition, lighting, and mood only.

## Prompt skeleton

```text
Use case: compositing
Asset type: text-free background plate for a 1254×1254 Chinese ecommerce hero
Primary request: Place the exact supplied product in a premium dark gaming showroom and integrate the exact 魔龙姬 IP character with a believable product interaction.
Composition: keep product and character in the upper-right; reserve the left 37% and bottom 19% as low-detail safe zones for locked overlays; preserve square framing.
Product: preserve exact chassis, proportions, lid pattern, logo, hinges, vents, ports, keyboard, and screen from the supplied white-background images.
IP: preserve the bundled character's red ponytail, dragon horns, red eyes, purple-black outfit, boots, and spear; one character only.
Lighting: controlled blue/cyan airflow with limited orange accents, dark neutral showroom, realistic contact shadows.
Constraints: no text, price, selling panel, promotion strip, gift panel, badge, watermark, extra product, or invented feature.
Avoid: RGB lighting attached to the chassis unless proven by input, malformed ports, duplicate laptop parts, character blocking the product, busy left or bottom safe zones.
```

## Plate geometry

- Canvas: 1254×1254.
- Left safe zone: x=0–465.
- Bottom safe zone: y=1008–1253.
- Main product target: x=500–1135, y=380–940.
- IP target: x=930–1235, y=65–770.
- Keep the spear within the upper-right and away from overlay zones.

## Thumbnail check

At 160×160, confirm that the product silhouette and red-haired IP remain recognizable, while the locked selling and price overlays remain the strongest readable elements.

