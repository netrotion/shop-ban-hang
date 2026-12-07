class_name BossSkillsExpEngine
extends RefCounted

## Shared 3D Multi-Stage & Anti-Air Skill Choreography Engine for all 20 Expansion Bosses (S13..S24, E8..E15).
## Supports 12 distinct multi-stage combat templates (with per-boss custom labels, colors, kinematics, counts,
## inclined 3D beams, aerial spheres, tall sky pillars, aerial blitzes, and vertical vortex pulls).


static func start_choreo(
	b: Variant,
	sk: int,
	cfg: Dictionary,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager
) -> void:
	var mode: String = String(cfg.get("template", "radial_3d"))
	var pc: Color = b.pcol()
	var sc: Color = b.secondary_color
	var gy: float = b.pos3.y
	b.skill_col = 8
	b.sub_stage = 0
	b.sub_step = 0
	b.step_cd = 0.0
	b.state_timer = float(cfg.get("windup", 0.38)) * b.pace()
	b.target_pos = Vector3(focus_pos.x, focus_pos.y, focus_pos.z)
	if vfx != null:
		vfx.spawn_burst(b.muzzle_3d(), pc, 10, 6.2, true)
	if audio != null:
		audio.play_sfx("boss_roar" if sk >= 9 else "magic", 0.06, -4.5)

	match mode:
		"laser_sweep_3d":
			b.custom_air_override = true
			if vfx != null:
				var end_p: Vector3 = b.muzzle_3d() + b.aim_vel(b.muzzle_3d(), focus_pos, 22.0, 0.4).normalized() * 22.0
				vfx.spawn_hazard_lane(b.muzzle_3d(), end_p, 0.95, b.state_timer + 0.55, pc, b.dmg(1.10))
		"tall_pillar_grid":
			if vfx != null:
				var cnt_p: int = int(cfg.get("pillars", 5))
				for pi in range(cnt_p):
					var ang: float = float(pi) * (TAU / float(maxi(1, cnt_p))) + b.spiral_angle
					var r_p: float = 3.5 + float(pi % 2) * 4.2
					var spot: Vector3 = b.clamp_arena(Vector3(focus_pos.x + cos(ang) * r_p, gy, focus_pos.z + sin(ang) * r_p))
					vfx.spawn_ground_telegraph(spot, 2.8, b.state_timer + 0.25, pc if pi % 2 == 0 else sc, b.dmg(1.05), true, b.sigil_tex, 11.5)
		"aerial_sphere_barrage":
			b.custom_air_override = true
			if vfx != null:
				var cnt_s: int = int(cfg.get("spheres", 3))
				for si in range(cnt_s):
					var off := Vector3((float(si) - float(cnt_s - 1) * 0.5) * 3.8, clampf(focus_pos.y + 1.4, 2.2, 8.5), (float(si % 2) - 0.5) * 2.4)
					vfx.spawn_aerial_sphere_aoe(b.clamp_arena(focus_pos + off), 3.2, b.state_timer + 0.35, pc if si % 2 == 0 else sc, b.dmg(1.08), gy)
		"aerial_blitz_dive":
			b.custom_air_override = true
			b.desired_scale = Vector3(0.92, 1.15, 1.0)
			if vfx != null:
				vfx.spawn_shockwave_ring(b.pos3, 10.5, sc, 16.0, true)
		"ultimate_cataclysm":
			b.custom_air_override = true
			b.guard_dmg_mult = 0.72
			if vfx != null:
				vfx.spawn_shockwave_ring(b.pos3, 18.0, pc, 18.0, true)
				vfx.spawn_aerial_sphere_aoe(Vector3(focus_pos.x, maxf(3.0, focus_pos.y + 0.8), focus_pos.z), 4.2, b.state_timer + 0.45, pc, b.dmg(1.25), gy)
				for ui in range(4):
					var ua: float = float(ui) * (TAU / 4.0) + 0.4
					var up: Vector3 = b.clamp_arena(Vector3(focus_pos.x + cos(ua) * 5.2, gy, focus_pos.z + sin(ua) * 5.2))
					vfx.spawn_ground_telegraph(up, 3.0, b.state_timer + 0.35, sc, b.dmg(1.12), true, b.sigil_tex, 12.5)
		_:
			if vfx != null:
				vfx.spawn_shockwave_ring(b.pos3, 9.0, pc, 15.0, true)


static func step_choreo(
	b: Variant,
	sk: int,
	cfg: Dictionary,
	delta: float,
	world_map: World3DMap,
	focus_pos: Vector3,
	vfx: VfxManager,
	audio: AudioManager,
	actions: Array[Dictionary]
) -> void:
	var mode: String = String(cfg.get("template", "radial_3d"))
	var kin_mode: String = String(cfg.get("kin", "straight"))
	var pc: Color = b.pcol()
	var sc: Color = b.secondary_color
	var count: int = maxi(4, int(cfg.get("count", 8)))
	var spd: float = float(cfg.get("speed", 16.5))
	var climb_goal: float = clampf(maxf(b.base_hover_height, focus_pos.y * 0.82 + 1.8), 1.8, 9.5)

	b.state_timer -= delta
	b.face_toward(Vector3(focus_pos.x - b.pos3.x, 0.0, focus_pos.z - b.pos3.z))

	if b.sub_stage == 0:
		b.skill_col = 8
		b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 8.0))
		if b.custom_air_override:
			b.air_height = lerpf(b.air_height, climb_goal, minf(1.0, delta * 9.5))
		if b.state_timer <= 0.0:
			b.sub_stage = 1
			b.sub_step = 0
			b.step_cd = 0.0
			b.state_timer = float(cfg.get("active_dur", 1.15)) * b.pace()
			if audio != null:
				audio.play_sfx("boss_explode" if sk >= 9 else "magic", 0.10, -4.0)
	elif b.sub_stage == 1:
		b.skill_col = 9 + (int(floor(b.anim_time * 12.0)) % 3)
		b.step_cd -= delta
		if b.custom_air_override:
			b.air_height = lerpf(b.air_height, climb_goal, minf(1.0, delta * 8.5))

		if mode == "aerial_blitz_dive":
			var to_t := Vector3(focus_pos.x - b.pos3.x, 0.0, focus_pos.z - b.pos3.z)
			var dir_t: Vector3 = to_t.normalized() if to_t.length_squared() > 0.01 else b.aim_dir
			b.vel3 = dir_t * (b.base_move_speed * 2.45)
			b.pos3 += b.vel3 * delta
			if b.afterimage_cd <= 0.0:
				b.afterimage_cd = 0.09
				b.spawn_afterimage(vfx, pc, 0.24)
			if b.step_cd <= 0.0:
				b.step_cd = 0.24 * b.pace()
				var muz: Vector3 = b.muzzle_3d()
				actions.append({
					"type": "spawn_orb",
					"pos": muz,
					"vel": b.aim_vel(muz, focus_pos, spd * 1.12, 0.65),
					"damage": b.dmg(0.95),
					"color": pc,
					"scale": 1.15,
					"vfx_sheet": b.proj_sheet,
					"kin": {"mode": kin_mode, "spherical_3d": true, "climb_vel": 1.8},
				})
				actions.append({
					"type": "slam_aoe",
					"center": muz,
					"radius": 4.2,
					"damage": b.dmg(0.92),
					"is_sphere_3d": true,
				})
		elif mode == "vortex_pull_3d":
			if b.step_cd <= 0.0:
				b.step_cd = 0.28 * b.pace()
				var muz2: Vector3 = b.muzzle_3d()
				actions.append({
					"type": "pull_push",
					"center": muz2,
					"radius": 18.0,
					"strength": float(cfg.get("pull_strength", 9.5)),
					"vertical_mult": 0.72,
				})
				for vi in range(maxi(4, count / 2)):
					var va: float = b.spiral_angle + float(vi) * (TAU / float(maxi(4, count / 2)))
					var vdir := Vector3(cos(va), clampf((focus_pos.y - muz2.y) * 0.14, -0.45, 0.65), sin(va)).normalized()
					actions.append({
						"type": "spawn_orb",
						"pos": muz2,
						"vel": vdir * spd,
						"damage": b.dmg(0.88),
						"color": sc if vi % 2 == 0 else pc,
						"scale": 1.12,
						"vfx_sheet": b.proj_sheet,
						"kin": {"mode": kin_mode, "spherical_3d": true},
					})
				b.spiral_angle += 0.42
		elif mode == "laser_sweep_3d":
			if b.step_cd <= 0.0:
				b.step_cd = 0.26 * b.pace()
				var muz3: Vector3 = b.muzzle_3d()
				var beam_dir: Vector3 = b.aim_vel(muz3, focus_pos, 24.0, 0.5).normalized()
				var sweep_dir: Vector3 = beam_dir.rotated(Vector3.UP, (float(b.sub_step) - 1.5) * 0.18)
				if vfx != null:
					vfx.spawn_hazard_lane(muz3, muz3 + sweep_dir * 24.0, 0.85, 0.34, pc if b.sub_step % 2 == 0 else sc, b.dmg(1.05))
				actions.append({
					"type": "spawn_wave",
					"pos": muz3,
					"vel": sweep_dir * (spd * 1.2),
					"damage": b.dmg(0.95),
					"color": pc,
					"scale": 1.24,
					"vfx_sheet": b.proj_sheet,
					"kin": {"mode": "accel_lance", "spherical_3d": true},
				})
				b.sub_step += 1
		else:
			# Radial 3D, Spiral Fan, Tall Pillar Grid, Aerial Sphere Barrage, Homing Volley, Ultimate Cataclysm
			if b.step_cd <= 0.0:
				b.step_cd = 0.30 * b.pace()
				var muz4: Vector3 = b.muzzle_3d()
				var wave_n: int = maxi(4, count)
				for wi in range(wave_n):
					var wa: float = b.spiral_angle + float(wi) * (TAU / float(wave_n))
					var w_vel: Vector3
					if wi % 3 == 0:
						w_vel = b.aim_vel(muz4, focus_pos, spd, 0.75).rotated(Vector3.UP, (float(wi % 5) - 2.0) * 0.11)
					else:
						var dy_bias: float = clampf((focus_pos.y + 0.8 - muz4.y) / 11.0, -0.35, 0.72)
						w_vel = Vector3(cos(wa), dy_bias, sin(wa)).normalized() * spd
					actions.append({
						"type": "spawn_orb",
						"pos": muz4,
						"vel": w_vel,
						"damage": b.dmg(0.90 if sk < 9 else 1.04),
						"color": pc if wi % 2 == 0 else sc,
						"scale": 1.18 if sk >= 9 else 1.05,
						"vfx_sheet": b.proj_sheet,
						"kin": {
							"mode": kin_mode,
							"origin": muz4,
							"target": focus_pos,
							"spherical_3d": true,
							"climb_vel": 1.2 if focus_pos.y > 2.0 else 0.0,
						},
					})
				if mode == "ultimate_cataclysm" or mode == "aerial_sphere_barrage":
					actions.append({
						"type": "slam_aoe",
						"center": Vector3(focus_pos.x, maxf(2.4, focus_pos.y), focus_pos.z),
						"radius": 4.4,
						"damage": b.dmg(1.05),
						"is_sphere_3d": true,
					})
				b.spiral_angle += 0.36
				b.sub_step += 1

		if b.state_timer <= 0.0:
			b.sub_stage = 2
			b.state_timer = 0.32 * b.pace()
			b.guard_dmg_mult = 1.0
	else:
		b.skill_col = 11
		b.vel3 = b.vel3.lerp(Vector3.ZERO, minf(1.0, delta * 9.0))
		if b.state_timer <= 0.0:
			b.custom_air_override = false
			b.desired_scale = Vector3.ONE
			b.state = CampaignBoss.State.STALK
			b.state_timer = randf_range(0.55, 0.95) * b.pace()
