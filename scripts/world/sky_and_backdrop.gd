class_name SkyAndBackdrop
extends Node3D

## Manages WorldEnvironment (ACES + Calibrated HDR Bloom + SSAO + Ground-Only Horizon Mist),
## Masterpiece HD-2D / Terraria-Inspired Pixel Sky Shader (4-Stop Gradient, Cellular Cumulus Shelf,
## Milky Way Nebula, Cratered Moon / Sun Rays, 3-Layer 360° Mountain Silhouettes),
## and 2-Tier 3D Curved Parallax Volumetric Pixel-Art Cloud Rings (Albedo + 3D Normal + Silver Lining)!

var world_env: WorldEnvironment
var env: Environment
var sky_mat: ShaderMaterial
var sun_light: DirectionalLight3D
var cam_attrs: CameraAttributesPractical

var cloud_ring: Node3D
var cloud_ring_far: Node3D
var cloud_mat: ShaderMaterial
var cloud_mat_far: ShaderMaterial

var time_preset: int = 0 # 0 = Hoàng Hôn Lửa Đuốc, 1 = Nắng Sớm Trong Trẻo, 2 = Đêm Tinh Vân Aether
var boss_blood_moon: float = 0.0
var boss_atmo_weight: float = 0.0
var active_boss_id: String = ""
var active_boss_enraged_day: bool = false


func setup() -> void:
	var sky_sh: Shader = load("res://shaders/pixel_sky_lowpoly.gdshader") as Shader
	sky_mat = ShaderMaterial.new()
	sky_mat.shader = sky_sh
	var sky := Sky.new()
	sky.sky_material = sky_mat

	env = Environment.new()
	env.background_mode = Environment.BG_SKY
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	env.ambient_light_sky_contribution = 0.68
	env.tonemap_mode = Environment.TONE_MAPPER_ACES
	env.tonemap_exposure = 1.06

	env.glow_enabled = true
	env.glow_normalized = true
	env.glow_intensity = 0.82
	env.glow_strength = 1.10
	env.glow_bloom = 0.0
	env.glow_hdr_threshold = 1.02
	env.glow_blend_mode = Environment.GLOW_BLEND_MODE_SCREEN

	env.ssao_enabled = true
	env.ssao_radius = 0.75
	env.ssao_intensity = 1.25

	# Subtle ground-only horizon aerial perspective so the far meadow edge melts smoothly into misty foothills (sky stays 100% crisp!)
	env.fog_enabled = true
	env.fog_mode = Environment.FOG_MODE_EXPONENTIAL
	env.fog_density = 0.0026
	env.fog_sky_affect = 0.0
	env.fog_light_energy = 0.92

	world_env = WorldEnvironment.new()
	world_env.environment = env
	add_child(world_env)

	sun_light = DirectionalLight3D.new()
	sun_light.shadow_enabled = true
	sun_light.directional_shadow_max_distance = 58.0
	sun_light.shadow_bias = 0.03
	sun_light.shadow_normal_bias = 1.15
	sun_light.shadow_blur = 1.15
	add_child(sun_light)

	cam_attrs = CameraAttributesPractical.new()
	cam_attrs.dof_blur_far_enabled = false
	cam_attrs.dof_blur_far_distance = 120.0
	cam_attrs.dof_blur_far_transition = 24.0
	cam_attrs.dof_blur_near_enabled = false
	cam_attrs.dof_blur_near_distance = 6.5
	cam_attrs.dof_blur_near_transition = 2.8
	cam_attrs.dof_blur_amount = 0.045

	_build_lowpoly_cloud_ring()
	apply_preset(0)


func _make_curved_cloud_arc_mesh(width: float, height: float, radius: float, row_idx: int, segs: int = 8) -> ArrayMesh:
	var verts := PackedVector3Array()
	var norms := PackedVector3Array()
	var uvs := PackedVector2Array()
	var half_h: float = height * 0.5
	var v_top: float = float(row_idx) * 0.25 + 0.008
	var v_bot: float = float(row_idx + 1) * 0.25 - 0.008
	var u_min: float = 0.005
	var u_max: float = 0.995
	var arc_ang: float = width / maxf(10.0, radius)

	for si in range(segs):
		var t0: float = float(si) / float(segs)
		var t1: float = float(si + 1) / float(segs)
		var a0: float = (t0 - 0.5) * arc_ang
		var a1: float = (t1 - 0.5) * arc_ang
		var x0: float = sin(a0) * radius
		var z0: float = radius - cos(a0) * radius
		var x1: float = sin(a1) * radius
		var z1: float = radius - cos(a1) * radius
		var n0 := Vector3(-sin(a0), 0.0, cos(a0))
		var n1 := Vector3(-sin(a1), 0.0, cos(a1))
		var u0: float = lerpf(u_min, u_max, t0)
		var u1: float = lerpf(u_min, u_max, t1)

		var tl := Vector3(x0, half_h, z0)
		var tr := Vector3(x1, half_h, z1)
		var bl := Vector3(x0, -half_h, z0)
		var br := Vector3(x1, -half_h, z1)

		verts.append(tl); norms.append(n0); uvs.append(Vector2(u0, v_top))
		verts.append(bl); norms.append(n0); uvs.append(Vector2(u0, v_bot))
		verts.append(br); norms.append(n1); uvs.append(Vector2(u1, v_bot))

		verts.append(tl); norms.append(n0); uvs.append(Vector2(u0, v_top))
		verts.append(br); norms.append(n1); uvs.append(Vector2(u1, v_bot))
		verts.append(tr); norms.append(n1); uvs.append(Vector2(u1, v_top))

	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = norms
	arrays[Mesh.ARRAY_TEX_UV] = uvs
	var am := ArrayMesh.new()
	am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return am


func _build_lowpoly_cloud_ring() -> void:
	cloud_ring_far = Node3D.new()
	add_child(cloud_ring_far)
	cloud_ring = Node3D.new()
	add_child(cloud_ring)

	# HD-2D Volumetric Pixel-Art Cloud Card Shader:
	# Samples synchronized 4-variant RGBA Albedo + 3D Normal Map for dynamic sun/moon lighting & silver lining!
	var csh := Shader.new()
	csh.code = """
shader_type spatial;
render_mode unshaded, fog_disabled, cull_disabled, depth_draw_never;
uniform sampler2D tex_alb : source_color, filter_nearest, repeat_disable;
uniform sampler2D tex_nrm : hint_normal, filter_nearest, repeat_disable;
uniform vec3 sun_dir = vec3(0.0, 0.55, 0.83);
uniform vec3 col_highlight : source_color = vec3(1.0, 1.0, 1.0);
uniform vec3 col_lit : source_color = vec3(0.95, 0.98, 1.0);
uniform vec3 col_mid : source_color = vec3(0.80, 0.89, 0.99);
uniform vec3 col_shadow : source_color = vec3(0.54, 0.69, 0.88);
uniform vec3 col_rim : source_color = vec3(1.0, 0.95, 0.82);
uniform float layer_opacity : hint_range(0.0, 1.0) = 0.96;
varying vec3 w_pos;
varying vec3 w_tan;
varying vec3 w_up;
varying vec3 w_fwd;
void vertex() {
	w_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	w_tan = normalize((MODEL_MATRIX * vec4(1.0, 0.0, 0.0, 0.0)).xyz);
	w_up = normalize((MODEL_MATRIX * vec4(0.0, 1.0, 0.0, 0.0)).xyz);
	w_fwd = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz);
}
void fragment() {
	vec4 alb = texture(tex_alb, UV);
	if (alb.a < 0.04) {
		discard;
	}
	vec3 tn = texture(tex_nrm, UV).xyz * 2.0 - 1.0;
	vec3 wn = normalize(w_tan * tn.x + w_up * tn.y + w_fwd * tn.z);
	vec3 s_dir = normalize(sun_dir);
	float lum = dot(alb.rgb, vec3(0.299, 0.587, 0.114));
	float baked_v = clamp((lum - 0.60) / 0.40, 0.0, 1.0);
	float sun_ndl = dot(wn, s_dir) * 0.5 + 0.5;
	float shade = clamp(baked_v * 0.74 + sun_ndl * 0.30 - 0.02, 0.0, 1.0);
	float q_s = floor(shade * 4.0) / 3.0;
	vec3 c_out;
	if (q_s < 0.20) {
		c_out = col_shadow;
	} else if (q_s < 0.50) {
		c_out = col_mid;
	} else if (q_s < 0.82) {
		c_out = col_lit;
	} else {
		c_out = col_highlight;
	}
	vec3 v_ray = normalize(w_pos - INV_VIEW_MATRIX[3].xyz);
	float sun_align = max(dot(v_ray, s_dir), 0.0);
	float rim_edge = clamp((1.0 - clamp(tn.z, 0.0, 1.0)) * 0.85 + (1.0 - alb.a) * 0.65, 0.0, 1.0);
	float silver = pow(sun_align, 4.0) * smoothstep(0.22, 0.82, rim_edge) * 0.60;
	ALBEDO = c_out + col_rim * silver;
	ALPHA = alb.a * layer_opacity;
}
"""
	var alb_tex: Texture2D = AssetLoader.load_png("res://assets/tiles/cloud_puff_albedo.png")
	var nrm_tex: Texture2D = AssetLoader.load_png("res://assets/tiles/cloud_puff_normal.png")

	cloud_mat_far = ShaderMaterial.new()
	cloud_mat_far.shader = csh
	cloud_mat_far.render_priority = -12
	cloud_mat_far.set_shader_parameter("tex_alb", alb_tex)
	cloud_mat_far.set_shader_parameter("tex_nrm", nrm_tex)
	cloud_mat_far.set_shader_parameter("layer_opacity", 0.78)

	cloud_mat = ShaderMaterial.new()
	cloud_mat.shader = csh
	cloud_mat.render_priority = -11
	cloud_mat.set_shader_parameter("tex_alb", alb_tex)
	cloud_mat.set_shader_parameter("tex_nrm", nrm_tex)
	cloud_mat.set_shader_parameter("layer_opacity", 0.96)

	# Tier 1: Outer Far Cloud Ring (12 atmospheric horizon cloud banks & streamers, zero intra-ring overlap!)
	for fi in range(12):
		var f_ang: float = float(fi) * TAU / 12.0 + 0.14
		var f_dist: float = 92.0 + float(fi % 3) * 3.5
		var f_y: float = 15.0 + float((fi * 3) % 4) * 3.2
		var f_w: float = 33.0 + float(fi % 3) * 3.0
		var f_h: float = f_w * 0.25
		var f_row: int = (fi + 1) % 4
		var f_mi := MeshInstance3D.new()
		f_mi.mesh = _make_curved_cloud_arc_mesh(f_w, f_h, f_dist, f_row, 8)
		f_mi.position = Vector3(cos(f_ang) * f_dist, f_y, sin(f_ang) * f_dist)
		f_mi.rotation.y = atan2(-f_mi.position.x, -f_mi.position.z)
		if fi % 2 == 1:
			f_mi.scale.x = -1.0
		f_mi.material_override = cloud_mat_far
		f_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		cloud_ring_far.add_child(f_mi)

	# Tier 2: Inner Hero Cumulus Ring (10 crisp foreground parallax clouds, staggered in azimuth & altitude!)
	for ni in range(10):
		var n_ang: float = float(ni) * TAU / 10.0 + 0.36
		var n_dist: float = 66.0 + float(ni % 3) * 3.0
		var n_y: float = 15.2 + float((ni * 5) % 4) * 3.4
		var n_w: float = 25.5 + float(ni % 3) * 2.5
		var n_h: float = n_w * 0.25
		var n_row: int = ni % 4
		var n_mi := MeshInstance3D.new()
		n_mi.mesh = _make_curved_cloud_arc_mesh(n_w, n_h, n_dist, n_row, 8)
		n_mi.position = Vector3(cos(n_ang) * n_dist, n_y, sin(n_ang) * n_dist)
		n_mi.rotation.y = atan2(-n_mi.position.x, -n_mi.position.z)
		if ni % 2 == 1:
			n_mi.scale.x = -1.0
		n_mi.material_override = cloud_mat
		n_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		cloud_ring.add_child(n_mi)


func apply_preset(idx: int) -> void:
	time_preset = posmod(idx, 3)
	clear_boss_atmosphere()


func snap_boss_atmosphere(p_boss_id: String, weight: float = 0.92, enraged_day: bool = false) -> void:
	active_boss_id = p_boss_id
	active_boss_enraged_day = enraged_day
	boss_atmo_weight = clampf(weight, 0.0, 1.0)
	boss_blood_moon = boss_atmo_weight if p_boss_id == "boss_malakor" else 0.0


func clear_boss_atmosphere() -> void:
	boss_atmo_weight = 0.0
	boss_blood_moon = 0.0
	active_boss_id = ""
	active_boss_enraged_day = false


func get_time_label() -> String:
	var w_now: float = maxf(boss_atmo_weight, boss_blood_moon)
	if w_now > 0.30 and active_boss_id != "":
		if active_boss_enraged_day and active_boss_id == "boss_e5_seraphina_prism_empress":
			return "Bạch Nhật Khúc Xạ Tử Thần (Seraphina)"
		var binfo: Dictionary = CampaignRoster.get_boss(active_boss_id)
		var atmo: Dictionary = binfo.get("atmosphere", {})
		var dlbl: String = String(atmo.get("domain_label", ""))
		if dlbl != "":
			return dlbl
	if boss_blood_moon > 0.35:
		return "Đêm Huyết Nguyệt (Boss)"
	match time_preset:
		0:
			return "Hoàng Hôn Lửa Đuốc"
		1:
			return "Nắng Sớm Trong Trẻo"
		_:
			return "Đêm Tinh Vân Aether"


func update_lighting(delta: float, boss_phase: int, active_boss: BossBase = null) -> void:
	var defeat_eclipse_hold: bool = (
		active_boss != null
		and is_instance_valid(active_boss)
		and active_boss.is_defeated
		and active_boss.has_method("keep_eclipse_sky_during_defeat")
		and bool(active_boss.call("keep_eclipse_sky_during_defeat"))
	)
	var has_live_boss: bool = (
		active_boss != null
		and is_instance_valid(active_boss)
		and ((not active_boss.is_defeated and active_boss.hp > 0) or defeat_eclipse_hold)
	)
	if has_live_boss:
		active_boss_id = active_boss.boss_id
		active_boss_enraged_day = active_boss.is_daytime_enraged()
		var target_w: float = 1.0 if (defeat_eclipse_hold or boss_phase >= 3) else (0.90 if boss_phase == 2 else 0.72)
		boss_atmo_weight = lerpf(boss_atmo_weight, target_w, minf(1.0, delta * 2.4))
		boss_blood_moon = boss_atmo_weight if active_boss_id == "boss_malakor" else lerpf(boss_blood_moon, 0.0, minf(1.0, delta * 3.0))
	elif boss_phase > 0:
		var target_bm: float = 1.0 if boss_phase >= 2 else 0.65
		boss_blood_moon = lerpf(boss_blood_moon, target_bm, minf(1.0, delta * 2.2))
		boss_atmo_weight = lerpf(boss_atmo_weight, target_bm, minf(1.0, delta * 2.2))
	else:
		boss_atmo_weight = lerpf(boss_atmo_weight, 0.0, minf(1.0, delta * 2.0))
		boss_blood_moon = lerpf(boss_blood_moon, 0.0, minf(1.0, delta * 2.0))
		if boss_atmo_weight < 0.015:
			active_boss_id = ""
			active_boss_enraged_day = false

	if cloud_ring != null:
		cloud_ring.rotation.y += delta * 0.0080
	if cloud_ring_far != null:
		cloud_ring_far.rotation.y += delta * 0.0042

	var zen_c: Color
	var upp_c: Color
	var mid_c: Color
	var hor_c: Color
	var hglow_c: Color
	var cld_hi: Color
	var cld_lit: Color
	var cld_mid: Color
	var cld_shd: Color
	var mtn_far: Color
	var mtn_mid: Color
	var mtn_near: Color
	var sun_c: Color
	var sun_e: float
	var amb_e: float
	var stars: float
	var nebula: float
	var cld_cov: float
	var sun_rot: Vector3

	if time_preset == 0:
		# Hoàng Hôn Lửa Đuốc — Painterly violet twilight fading into molten peach-coral & rose cumulus!
		zen_c = Color("#18163a")
		upp_c = Color("#34245c")
		mid_c = Color("#763d6d")
		hor_c = Color("#e07c64")
		hglow_c = Color("#ffbf70")
		cld_hi = Color("#fff4d6")
		cld_lit = Color("#ffe3b8")
		cld_mid = Color("#e6919c")
		cld_shd = Color("#613b66")
		mtn_far = Color("#6e4472")
		mtn_mid = Color("#462c54")
		mtn_near = Color("#241b36")
		sun_c = Color("#ffc486")
		sun_e = 1.50
		amb_e = 0.74
		stars = 0.42
		nebula = 0.34
		cld_cov = 0.46
		sun_rot = Vector3(-22.0, -32.0, 0.0)
	elif time_preset == 1:
		# Nắng Sớm Trong Trẻo — Vibrant Terraria/Ghibli cerulean sky with crisp sunlit snow-cream & periwinkle cumulus!
		zen_c = Color("#164899")
		upp_c = Color("#2c72c9")
		mid_c = Color("#5aa6e8")
		hor_c = Color("#b2e1ff")
		hglow_c = Color("#fff2cc")
		cld_hi = Color("#ffffff")
		cld_lit = Color("#f3f8ff")
		cld_mid = Color("#cde0fa")
		cld_shd = Color("#7da3d6")
		mtn_far = Color("#76aed9")
		mtn_mid = Color("#4a80b2")
		mtn_near = Color("#2a5e6e")
		sun_c = Color("#fff1d6")
		sun_e = 1.82
		amb_e = 0.88
		stars = 0.0
		nebula = 0.0
		cld_cov = 0.44
		sun_rot = Vector3(-34.0, -34.0, 0.0)
	else:
		# Đêm Tinh Vân Aether — Deep cosmos, luminous cratered Moon, sweeping teal-violet Milky Way & moonlit clouds!
		zen_c = Color("#060918")
		upp_c = Color("#0e1636")
		mid_c = Color("#182954")
		hor_c = Color("#2b4b78")
		hglow_c = Color("#6ec8ff")
		cld_hi = Color("#c4e4ff")
		cld_lit = Color("#94c4f0")
		cld_mid = Color("#466596")
		cld_shd = Color("#1c2848")
		mtn_far = Color("#243d66")
		mtn_mid = Color("#162745")
		mtn_near = Color("#0d1a2e")
		sun_c = Color("#9cc2ff")
		sun_e = 0.76
		amb_e = 0.48
		stars = 1.0
		nebula = 0.92
		cld_cov = 0.40
		sun_rot = Vector3(-24.0, 14.0, 0.0)

	var b_neb_a: Color = Color("#bd2856")
	var b_neb_b: Color = Color("#f2506b")
	var b_disc_hi: Color = Color("#ff5666")
	var b_disc_lo: Color = Color("#5c0f22")
	var w_atmo: float = maxf(boss_atmo_weight, boss_blood_moon)

	if w_atmo > 0.01:
		var bid_key: String = active_boss_id if active_boss_id != "" else "boss_malakor"
		var binfo_s: Dictionary = CampaignRoster.get_boss(bid_key)
		var atmo: Dictionary = binfo_s.get("atmosphere", {})
		if active_boss_enraged_day and bid_key == "boss_e5_seraphina_prism_empress":
			# Daytime Enraged Seraphina: Blinding Solar-Gold Prismatic Heaven!
			atmo = {
				"zenith": Color("#382864"), "upper": Color("#7c4698"), "mid": Color("#d886c4"), "horizon": Color("#fff0a8"),
				"glow": Color("#fff6b0"), "cloud_hi": Color("#ffffff"), "cloud_lit": Color("#fff6cc"), "cloud_mid": Color("#f6c6e8"), "cloud_shd": Color("#a472c8"),
				"mtn_far": Color("#b888cc"), "mtn_mid": Color("#865ca8"), "mtn_near": Color("#543676"),
				"sun_tint": Color("#fff4a4"), "sun_e": 1.92, "amb_e": 0.92, "stars": 0.32, "nebula": 0.92,
				"nebula_a": Color("#ffe268"), "nebula_b": Color("#62f4ff"), "disc_hi": Color("#fff8b8"), "disc_lo": Color("#f09848"),
			}
		var b_zen: Color = atmo.get("zenith", Color("#120410"))
		var b_upp: Color = atmo.get("upper", Color("#2e091c"))
		var b_mid: Color = atmo.get("mid", Color("#5c122a"))
		var b_hor: Color = atmo.get("horizon", Color("#942038"))
		var b_glw: Color = atmo.get("glow", Color("#ff4d64"))
		var b_chi: Color = atmo.get("cloud_hi", Color("#ffb2ba"))
		var b_clt: Color = atmo.get("cloud_lit", Color("#ff8a96"))
		var b_cmd: Color = atmo.get("cloud_mid", Color("#8c243c"))
		var b_csh: Color = atmo.get("cloud_shd", Color("#360b1a"))
		var b_mfr: Color = atmo.get("mtn_far", Color("#591529"))
		var b_mmd: Color = atmo.get("mtn_mid", Color("#380c1c"))
		var b_mnr: Color = atmo.get("mtn_near", Color("#1f0812"))
		var b_sun: Color = atmo.get("sun_tint", Color("#ff6678"))
		var b_sune: float = float(atmo.get("sun_e", 0.96))
		var b_ambe: float = float(atmo.get("amb_e", 0.54))
		var b_st: float = float(atmo.get("stars", 0.88))
		var b_nb: float = float(atmo.get("nebula", 0.85))
		b_neb_a = atmo.get("nebula_a", b_neb_a)
		b_neb_b = atmo.get("nebula_b", b_neb_b)
		b_disc_hi = atmo.get("disc_hi", b_disc_hi)
		b_disc_lo = atmo.get("disc_lo", b_disc_lo)

		zen_c = zen_c.lerp(b_zen, w_atmo * 0.92)
		upp_c = upp_c.lerp(b_upp, w_atmo * 0.92)
		mid_c = mid_c.lerp(b_mid, w_atmo * 0.92)
		hor_c = hor_c.lerp(b_hor, w_atmo * 0.92)
		hglow_c = hglow_c.lerp(b_glw, w_atmo * 0.88)
		cld_hi = cld_hi.lerp(b_chi, w_atmo * 0.88)
		cld_lit = cld_lit.lerp(b_clt, w_atmo * 0.88)
		cld_mid = cld_mid.lerp(b_cmd, w_atmo * 0.90)
		cld_shd = cld_shd.lerp(b_csh, w_atmo * 0.92)
		mtn_far = mtn_far.lerp(b_mfr, w_atmo * 0.90)
		mtn_mid = mtn_mid.lerp(b_mmd, w_atmo * 0.92)
		mtn_near = mtn_near.lerp(b_mnr, w_atmo * 0.94)
		sun_c = sun_c.lerp(b_sun, w_atmo * 0.86)
		sun_e = lerpf(sun_e, b_sune, w_atmo * 0.80)
		amb_e = lerpf(amb_e, b_ambe, w_atmo * 0.80)
		stars = lerpf(stars, b_st, w_atmo * 0.88)
		nebula = lerpf(nebula, b_nb, w_atmo * 0.92)

	sky_mat.set_shader_parameter("sky_zenith", zen_c)
	sky_mat.set_shader_parameter("sky_upper", upp_c)
	sky_mat.set_shader_parameter("sky_mid", mid_c)
	sky_mat.set_shader_parameter("sky_horizon", hor_c)
	sky_mat.set_shader_parameter("horizon_glow", hglow_c)
	sky_mat.set_shader_parameter("ground_horizon", mtn_near.darkened(0.28))
	sky_mat.set_shader_parameter("ground_bottom", Color("#0b0a14"))
	sky_mat.set_shader_parameter("cloud_lit", cld_lit)
	sky_mat.set_shader_parameter("cloud_mid", cld_mid)
	sky_mat.set_shader_parameter("cloud_shadow", cld_shd)
	sky_mat.set_shader_parameter("mountain_far", mtn_far)
	sky_mat.set_shader_parameter("mountain_mid", mtn_mid)
	sky_mat.set_shader_parameter("mountain_near", mtn_near)
	sky_mat.set_shader_parameter("sun_tint", sun_c)
	sky_mat.set_shader_parameter("star_intensity", stars)
	sky_mat.set_shader_parameter("nebula_intensity", nebula)
	sky_mat.set_shader_parameter("cloud_coverage", cld_cov)
	sky_mat.set_shader_parameter("is_blood_moon", boss_blood_moon)
	sky_mat.set_shader_parameter("boss_atmo", w_atmo)
	sky_mat.set_shader_parameter("boss_nebula_a", b_neb_a)
	sky_mat.set_shader_parameter("boss_nebula_b", b_neb_b)
	sky_mat.set_shader_parameter("boss_disc_hi", b_disc_hi)
	sky_mat.set_shader_parameter("boss_disc_lo", b_disc_lo)
	sky_mat.set_shader_parameter("time_mode", float(time_preset))

	sun_light.rotation_degrees = sun_rot
	var s_vec: Vector3 = Basis.from_euler(Vector3(deg_to_rad(sun_rot.x), deg_to_rad(sun_rot.y), deg_to_rad(sun_rot.z))).z.normalized()

	if cloud_mat != null:
		cloud_mat.set_shader_parameter("sun_dir", s_vec)
		cloud_mat.set_shader_parameter("col_highlight", cld_hi)
		cloud_mat.set_shader_parameter("col_lit", cld_lit)
		cloud_mat.set_shader_parameter("col_mid", cld_mid)
		cloud_mat.set_shader_parameter("col_shadow", cld_shd)
		cloud_mat.set_shader_parameter("col_rim", hglow_c)
	if cloud_mat_far != null:
		cloud_mat_far.set_shader_parameter("sun_dir", s_vec)
		cloud_mat_far.set_shader_parameter("col_highlight", cld_hi.lerp(hor_c, 0.12))
		cloud_mat_far.set_shader_parameter("col_lit", cld_lit.lerp(hor_c, 0.14))
		cloud_mat_far.set_shader_parameter("col_mid", cld_mid.lerp(hor_c, 0.16))
		cloud_mat_far.set_shader_parameter("col_shadow", cld_shd.lerp(hor_c, 0.18))
		cloud_mat_far.set_shader_parameter("col_rim", hglow_c)

	env.fog_light_color = hor_c.lerp(mtn_far, 0.35)
	env.fog_density = 0.0022 if time_preset == 1 else (0.0028 if time_preset == 0 else 0.0032)

	sun_light.light_color = sun_c
	sun_light.light_energy = sun_e
	env.ambient_light_energy = amb_e
	env.tonemap_exposure = 1.08
