# Godot 4.4+ 3D2D Architecture, Pitfalls & QA Reference

## 1. Godot 4.4 Strict GDScript Pitfalls
- **Never infer type from untyped Dictionary / Array (`Variant`)**:
  - BAD: `var dmg := item["damage"]` -> `Parse Error: Cannot infer the type of "dmg" variable`.
  - GOOD: `var dmg: int = item["damage"]` or `var rec: Dictionary = GameData.RECIPES[i]`.
- **Runtime PNG & WAV Loading Without Pre-existing `.godot/imported/`**:
  - Load PNG textures via `Image.load(ProjectSettings.globalize_path(res_path))` -> `ImageTexture.create_from_image(img)` (falling back to `ResourceLoader`).
  - Load 16-bit mono PCM `.wav` files by parsing RIFF chunks (`data` chunk offset + sample rate) into `AudioStreamWAV` (`format = FORMAT_16_BITS`, `mix_rate = 44100`, `loop_mode = LOOP_FORWARD` for BGM).
- **Safe Hitstop (`Engine.time_scale`)**:
  - Track hitstop expiry using `Time.get_ticks_msec()` (real wall-clock milliseconds), NOT `create_timer()`, so `Engine.time_scale = 0.08` always recovers reliably in `30–50ms`.

## 2. Game Feel Checklist
- **Movement**: Coyote time (`0.11s`), jump buffer (`0.12s`), variable jump cut on release, subtle squash/stretch or dust puff on landing.
- **Mining**: Crisp cursor highlight box, 4-stage pixel crack overlay, pitch-escalating pickaxe clink, colored pixel debris burst, magnetic item drop pickup (`2.8m` radius).
- **Combat & Bosses**: Hitstop (`35ms` melee / `55ms` crit or boss phase transition), camera trauma shake (`trauma^2`), white/gold `hit_flash` shader pulse, knockback impulse, floating damage numbers (gold on crit), telegraphed crimson dash lines (`0.42s`) before boss charges.

## 3. QA Gate Checklist (`--fixed-fps 60 -- --capture-qa`)
Before marking any build complete, inspect all `exports/qa_*.png` screenshots for:
1. Zero `SCRIPT ERROR`, `Parse Error`, or `Shader error` in console logs.
2. Crisp `FILTER_NEAREST` pixel edges with zero tile-atlas bleeding or UV stretch.
3. Balanced HDR glow: weapons, torches, crystals, and boss eyes glow warmly without bleaching characters or UI.
4. Clear silhouette contrast on surface (daylight + shadows), underground (dark caves + torch/crystal pools), and boss fight (night/blood-moon contrast + readable Boss HP bar).
5. Clean, readable Vietnamese/English HUD with no overlapping panels or clipped labels.
