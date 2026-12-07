---
name: godot-3d2d-structure
description: >-
  Architect, light, optimize, and visually verify Godot 4.4+ Forward+ 3D2D / HD-2D games
  (2.5D side-scrolling Terraria-like sandboxes and 3/4 tilt-shift RPG dioramas). Covers modular
  folder structure, chunked SurfaceTool meshing, deterministic 2.5D grid physics with one-way
  platforms, Layer 2 sprite vs Layer 1 weapon/torch lighting, game-feel juice (hitstop, trauma
  shake, floating damage numbers), Windows launchers, and mandatory --capture-qa visual verification.
---

# Godot 4.4+ 3D2D Game Structure & Architecture Skill

Distilled from PixelCine `pixelcine-godot-hd2d`, `godot_2d3d_studio`, and modular game-director engineering practices.

## 1. Modular Project Layout
Keep strict domain boundaries so world generation, rendering, physics, combat, and UI never devolve into a single monolith:
```text
project/
├── project.godot                # Godot 4.4 Forward+, 1600x900, MSAA 3D, Nearest Mipmap
├── Chay_Game_Godot.cmd          # Foreground Windows launcher
├── AGENTS.md                    # Workspace rules pointing to 3D2D skills
├── tools/
│   └── bake_game_assets.py      # Deterministic Python 3.12 PNG + WAV baker
├── assets/
│   ├── characters/              # *_albedo.png, *_normal.png, *_emissive.png
│   ├── creatures/               # Enemies & multi-phase Boss texture trios
│   ├── tiles/                   # Padded 384x384 world atlas + alpha foliage cards
│   ├── items/                   # 32x32 pixel UI & held-tool icons
│   └── audio/                   # 44.1kHz 16-bit PCM .wav SFX & looping BGM
├── shaders/
│   ├── char_2d3d_pbr.gdshader
│   ├── world_block_pbr.gdshader
│   ├── foliage_wind.gdshader
│   └── pixel_slash_vfx.gdshader
├── scenes/
│   └── main.tscn
└── scripts/
    ├── core/                    # asset_loader.gd, game_data.gd, audio_manager.gd
    ├── world/                   # world_grid.gd, chunk_renderer.gd, sky_and_backdrop.gd
    ├── entities/                # player_2d3d.gd, enemy_actor.gd, boss_*.gd, dropped_item.gd
    ├── combat/                  # vfx_manager.gd, projectile_3d.gd
    ├── ui/                      # game_hud.gd (hotbar, crafting, boss bar)
    └── main_game.gd             # Top-level orchestrator + --capture-qa test harness
```

## 2. Core Rendering & Performance Laws
1. **5-Tier 2.5D / HD-2D Depth Layering (`T0`–`T4`)**:
   - `T0` (`+Z` near camera): Subtle foreground bokeh foliage framing corners.
   - `T1` (`Z = 0`): Active gameplay blocks (`1m × 1m × 1m`), platforms, torches, characters, enemies, boss.
   - `T2` (`Z = -0.52m`): Darkened 3D cave/house backwalls catching torchlight & shadows.
   - `T3–T4` (`Z = -9m..-28m`): Parallax 3D forests, cliffs, mountains, and procedural sky.
2. **Layer 2 Multi-Pitch Sprite Quads vs Layer 1 Local Bounce Lights**:
   - Place 2D3D character/boss visual quads on `layers = 2` with `cast_shadow = SHADOW_CASTING_SETTING_OFF` (prevents ugly grazing self-shadows).
   - For `vframes = 24` multi-pitch characters (`8 Yaw × 3 Pitch`), compute camera elevation `elev_deg = rad_to_deg(atan2(cam.y - sprite_center.y, horiz_dist))` in `Actor2D3DVisual` to switch dynamically between Band 0 (`+8.5°`), Band 1 (*Góc nghiêng trên* `+28.0°` when `elev_deg >= 28.5°`), and Band 2 (*Góc nghiêng dưới* `-16.0°` when `elev_deg <= -4.0°`), tilt the quad gently via `EULER_ORDER_YXZ`, and keep the sun-facing `SHADOWS_ONLY` shadow proxy on `row % 8`.
   - Keep player weapon/lantern bounce lights on `light_cull_mask = 1` (or clamped shader `DIFFUSE_LIGHT <= vec3(0.96)`) so sprites stay saturated while illuminating nearby stone and walls.
3. **Chunked `SurfaceTool` Meshing & Pooled Cave Lights**:
   - Divide tile worlds into `16×16` chunks; emit only exposed block faces + visible backwalls (behind air).
   - Pool `20–24` non-shadow `OmniLight3D`s dynamically reassigned to the closest torches, furnaces, crystals, and lava blocks around the camera to guarantee `> 60 FPS`.
4. **Deterministic 2.5D Grid Swept-AABB Kinematics**:
   - For Terraria-style 2.5D X-Y worlds, resolve entity AABBs directly against the integer block grid (`X` pass then `Y` pass). This avoids 3D tile-seam snagging and supports crisp one-way wood platforms natively.
5. **Calibrated ACES Bloom & Safe Vietnamese UI Fonts**:
   - `tonemap_mode = TONE_MAPPER_ACES`, `glow_hdr_threshold = 1.02`, `glow_bloom = 0.0`, `glow_blend_mode = SCREEN`.
   - Use Godot's built-in UTF-8 default theme font for HUD/tooltips when showing Vietnamese diacritics (avoid ASCII-only pixel fonts like `VT323`).

## 3. Mandatory Deterministic Visual QA Workflow
0. **Windows `.cmd` Launcher Pitfall**: Always write `cd /d "%~dp0"` then `--path "." %*` — NEVER pass `--path "%~dp0"` directly, because `%~dp0` ends with `\` and escapes the closing quote (`\"`) in Windows C-runtime argv parsing!
1. Run asset baker (`D:\Programs\PY312\python.exe tools/bake_game_assets.py`).
2. Import resources headless (`Godot_v4.4.1-stable_win64_console.exe --path <dir> --headless --import`) and check for zero parse errors.
3. Run GPU Forward+ visual QA **without `--headless`** (Dummy renderer outputs black frames):
   ```powershell
   & "D:\LEVIETHUNG\SOURCE CODE\sandboxes\tools\godot4\Godot_v4.4.1-stable_win64_console.exe" --path "." --fixed-fps 60 -- --capture-qa
   ```
4. Visually inspect every saved `exports/qa_*.png` frame before finishing!

See [`references/architecture_and_qa.md`](./references/architecture_and_qa.md) for Godot 4.4 strict typing rules, direct PNG/WAV loaders, and hitstop safeguards.
