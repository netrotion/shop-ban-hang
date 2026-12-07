---
name: godot-3d2d-assets
description: >-
  Generate studio-grade True 2D3D / HD-2D pixel-PBR assets for Godot 4.4+ Forward+ games using
  Python 3.12 (NumPy + Pillow): 3D volumetric-to-pixel characters, creatures, and bosses with
  synchronized Albedo + 3D Normal + HDR Emissive texture trios, padded 32 texels/m world block
  atlases with zero UV bleeding, scalloped alpha-cutout foliage cards, 32x32 pixel item icons,
  and 16-bit PCM WAV SFX/BGM synthesis. Activate whenever creating or upgrading Godot 3D2D
  sprites, bosses, terrain textures, icons, or procedural game audio.
---

# Godot 4.4+ True 2D3D / HD-2D Asset Pipeline

Distilled from PixelCine 3D (`char_2d3d.py`, `hd2d_creatures.py`, `bake_diorama_assets.py`, `audio_synth.py`) for deterministic, zero-external-API Godot 4.4+ Forward+ production.

## Core Art-Direction Rules
1. **Unified Texel Density (`32 texels / meter`, `FILTER_NEAREST`, Zero Blur) & Multi-Pitch 24-View Characters**:
   - Every `1.0m × 1.0m` block face uses a crisp `32×32` pixel tile.
   - Standard `2.0m × 2.0m` character quads use `64×64` pixel cells; giant `4.0m × 4.0m` boss quads use `128×128` pixel cells.
   - **Mandatory 3-Pitch × 8-Yaw (`vframes = 24`) Character Standard**: All playable heroes and companions MUST bake 3 elevation pitch bands (`CHARACTER_PITCH_BANDS` in `lib_pixel_pbr.py`): Rows `0..7` Level (`+8.5°`), Rows `8..15` High-Angle Top-Tilt (*Góc nghiêng trên* `+28.0°`), and Rows `16..23` Low-Angle Bottom-Tilt (*Góc nghiêng dưới* `-16.0°`), with pitch-normalized horizontal face stampers and per-band `foot_row_from_bottom` framing safety margins.
2. **6-Tone Hue-Shifted Material Ramps**:
   - Shift shadows toward cool violet/indigo and highlights toward warm cream/gold.
   - Never apply chalk-white highlights to human cheeks (`skin[2..3]` only).
3. **Synchronized Texture Trios (`*_albedo.png`, `*_normal.png`, `*_emissive.png`)**:
   - **Albedo**: 6-tone hue-shifted pixel art + 3D crease AO + `1px` non-emissive selective outline (`sel-out` blending 72% deep espresso/plum ink with 28% interior pixel color).
   - **Normal**: Camera-tangent 3D normal `(Nx, Ny, Nz)` encoded to `[0..255]` (`n * 0.5 + 0.5`) from volumetric Z-buffer surfaces or multi-radius alpha-dome blur (`alpha_to_volume_normal`), so dynamic 3D torches, sun/moon, and weapon lights sculpt rounded pixel volume in real time.
   - **Emissive**: Un-outlined HDR glow mask for glowing rune blades, magic crystals, lava cracks, furnace coals, and boss eyes/maws. Keep skin, stone, and cloth at `(0,0,0,0)` so ACES bloom (`glow_hdr_threshold = 1.02`) never washes out the scene.
4. **Zero-Bleeding Padded Block Atlases (`384×384` = `8×8` slots of `48×48` with `8px` edge gutter)**:
   - Paint each `32×32` block tile into the center `[8..40]` of a `48×48` slot and replicate border texels across the `8px` margin (`PaddedAtlasBuilder`).
   - Map Godot `SurfaceTool` UVs strictly to the inner `32×32` region with `filter_nearest, repeat_disable`.
5. **Scalloped Alpha-Cutout Foliage (`>= 5px` Transparent Margin)**:
   - Foliage/canopy cards (`48×48` or `64×64`) must keep at least `5px` transparent margin around all 4 edges with multi-lobe leaf silhouettes and top-down canopy AO so square card edges never show.
6. **Runtime-Ready 16-bit Mono PCM `.wav` Audio**:
   - Synthesize SFX (mining hits, block breaks, sword swings, magic bolts, boss roars, pickups, UI clicks) and seamless looping BGM (`44100 Hz`, 16-bit PCM) via `WavSynth` in `scripts/lib_pixel_pbr.py`.

## Reusable Baker Library
Import [`scripts/lib_pixel_pbr.py`](./scripts/lib_pixel_pbr.py) from project tools (e.g., `tools/bake_game_assets.py`):
- `hex_rgb(h)`, `make_6tone_ramp(...)` — Hue-shifted palette constructors.
- `OrthoVolumeBuffer(w, h)` — Volumetric 3D ellipsoid/capsule/cone/ring rasterizer outputting `(albedo_img, normal_img, emissive_img)` with true 3D normals, crease AO, and non-emissive selective outlines.
- `height_to_normal(h_map, strength)` & `alpha_to_volume_normal(rgba_img, strength)` — Tile & sprite normal map generators.
- `PaddedAtlasBuilder(cols=8, rows=8, inner=32, pad=8)` — Builds synchronized `tiles_albedo.png`, `tiles_normal.png`, `tiles_emissive.png` with zero bleeding.
- `WavSynth` — Generates crisp retro/pixel `.wav` SFX & BGM tracks.

## Shader Pairing
See [`references/shader_and_pipeline_recipes.md`](./references/shader_and_pipeline_recipes.md) for matching Godot 4.4 GLSL shaders (`char_2d3d_pbr.gdshader`, `world_block_pbr.gdshader`, `foliage_wind.gdshader`, `pixel_slash_vfx.gdshader`).

## Verification Command
```powershell
& "D:\Programs\PY312\python.exe" "tools/bake_game_assets.py"
```
Confirm exit code `0`, verify non-empty PNG dimensions and `.wav` byte sizes, and inspect turnaround/in-engine renders visually.
