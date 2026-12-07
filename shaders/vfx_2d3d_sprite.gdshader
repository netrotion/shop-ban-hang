// Animated True 2D3D Pixel-PBR Combat VFX Shader (Slash Arcs, Flying Sword-Waves, Magic Bolts & Boss Orbs)
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;

uniform sampler2D albedo_sheet : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_sheet : filter_nearest, repeat_disable;
uniform sampler2D emissive_sheet : source_color, filter_nearest, repeat_disable;

uniform float hframes = 6.0;
uniform float vframes = 8.0;
uniform float col_idx = 0.0;
uniform float row_idx = 0.0;

uniform vec4 tint : source_color = vec4(1.0);
uniform vec4 emissive_tint : source_color = vec4(1.0);
uniform float emissive_energy : hint_range(0.0, 6.0) = 1.55;
uniform float normal_strength : hint_range(0.0, 2.0) = 0.95;

varying vec3 v_emi;

void fragment() {
	vec2 cell_uv = vec2(
		(UV.x + floor(col_idx)) / max(1.0, hframes),
		(UV.y + floor(row_idx)) / max(1.0, vframes)
	);

	vec4 alb = texture(albedo_sheet, cell_uv);
	vec4 emi = texture(emissive_sheet, cell_uv);
	vec3 n_raw = texture(normal_sheet, cell_uv).rgb * 2.0 - 1.0;

	ALBEDO = alb.rgb * tint.rgb;
	ALPHA = alb.a * tint.a;
	ALPHA_SCISSOR_THRESHOLD = 0.45;

	vec3 n_local = normalize(vec3(n_raw.x * normal_strength, n_raw.y * normal_strength, max(0.24, n_raw.z)));
	NORMAL = normalize(mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * n_local);
	if (!FRONT_FACING) {
		NORMAL.xz = -NORMAL.xz;
	}

	v_emi = emi.rgb * emi.a;
	// Keep shaded crescent energy body vividly readable even at night, while selective leading edge blooms cleanly!
	EMISSION = v_emi * emissive_tint.rgb * emissive_energy + ALBEDO * 0.42;
	ROUGHNESS = 0.85;
	SPECULAR = 0.12;
}

void light() {
	float ndl = dot(NORMAL, LIGHT);
	float wrapped = clamp((ndl + 0.45) / 1.45, 0.0, 1.0);
	float lit = floor(wrapped * 4.0 + 0.35) / 4.0;
	lit = mix(wrapped, lit, 0.55);
	float non_emi = 1.0 - clamp(max(v_emi.r, max(v_emi.g, v_emi.b)), 0.0, 1.0);
	vec3 contrib = lit * ATTENUATION * LIGHT_COLOR / PI * 0.44;
	DIFFUSE_LIGHT = min(DIFFUSE_LIGHT + contrib * non_emi, vec3(0.88));
}
