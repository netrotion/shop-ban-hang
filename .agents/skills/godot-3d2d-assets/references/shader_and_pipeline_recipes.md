# Godot 4.4+ 3D2D Shader & Asset Pipeline Recipes

## 1. Character / Creature / Boss Shader (`char_2d3d_pbr.gdshader`)
- `render_mode cull_disabled, depth_draw_opaque;`
- Samples `albedo_sheet`, `normal_sheet` (raw RGB `[0..1] -> [-1..1]`, NOT `hint_normal`), and `emissive_sheet` with `filter_nearest, repeat_disable`.
- Cell UV indexing: `vec2((UV.x + floor(col_idx)) / hframes, (UV.y + floor(row_idx)) / vframes)`.
- Transform local normal to view space: `NORMAL = normalize(mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * n_local);`.
- In `void light()`:
  - Wrapped toon-blended diffuse (`wrap = 0.38`, `toon_bands = 4.0`).
  - Protect non-emissive rich colors from whiteout: `DIFFUSE_LIGHT = min(DIFFUSE_LIGHT + contrib * non_emi, vec3(0.96));`.
  - Add crisp `1–2px` backlit rim (`pow(edge, 5.8)`) capped at `0.36`.
- Add `uniform float hit_flash : hint_range(0.0, 1.0) = 0.0;` blended into `ALBEDO` / `EMISSION` for punchy combat hit feedback.

## 2. Padded-Atlas 3D World Block Shader (`world_block_pbr.gdshader`)
- `uniform sampler2D albedo_atlas : source_color, filter_nearest, repeat_disable;`
- `uniform sampler2D normal_atlas : hint_normal, filter_nearest, repeat_disable;`
- `uniform sampler2D emissive_atlas : source_color, filter_nearest, repeat_disable;`
- Vertex `COLOR.rgb` carries per-face lighting/AO (e.g., `0.45` cool tint on cave backwalls, `0.78..1.0` corner AO on carved foreground blocks).
- Subtle macro world-space noise (`0.92 + 0.14 * vnoise(v_world_pos.xy * 0.28)`) breaks up tile repetition without blurring pixels.
- `EMISSION = emi.rgb * emi.a * emissive_energy;` makes ore crystals, magma cracks, furnace coals, and summoning runes bloom softly under ACES tonemapping.

## 3. Swaying Alpha-Cutout Foliage (`foliage_wind.gdshader`)
- `render_mode cull_disabled, depth_draw_opaque;`
- `ALPHA_SCISSOR_THRESHOLD = 0.5;`
- Displace top vertices (`1.0 - UV.y`) along `X` using travelling world-space gust `sin(v_world.x * 0.45 + TIME * 2.1)`.

## 4. Pixel-Quantized Slash Crescent VFX (`pixel_slash_vfx.gdshader`)
- `render_mode unshaded, blend_add, cull_disabled, depth_draw_never;`
- Quantize `UV` to a `32×32` grid: `vec2 puv = (floor(UV * 32.0) + 0.5) / 32.0;` so energy slashes obey strict pixel-art crispness while feeding HDR bloom.

## 5. Padded Atlas UV Formula (`384×384`, `8×8` slots, `48px` slot, `8px` pad)
For tile slot `(sx, sy)` (`0..7`):
```gdscript
const ATLAS_PX := 384.0
const SLOT_PX := 48.0
const PAD_PX := 8.0
const INNER_PX := 32.0

static func slot_uv_rect(sx: int, sy: int) -> Rect2:
	var u0 := (float(sx) * SLOT_PX + PAD_PX + 0.25) / ATLAS_PX
	var v0 := (float(sy) * SLOT_PX + PAD_PX + 0.25) / ATLAS_PX
	var du := (INNER_PX - 0.5) / ATLAS_PX
	var dv := (INNER_PX - 0.5) / ATLAS_PX
	return Rect2(u0, v0, du, dv)
```
The `0.25px` inner epsilon + `8px` replicated gutter guarantees 100% zero atlas seam bleeding at every camera distance and MSAA setting.
