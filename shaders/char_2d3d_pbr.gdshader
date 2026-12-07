// True 2D3D Character, Creature & Boss Pixel-PBR Shader (Godot 4.4 Forward+)
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;

uniform sampler2D albedo_sheet : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_sheet : filter_nearest, repeat_disable;
uniform sampler2D emissive_sheet : source_color, filter_nearest, repeat_disable;

uniform float hframes = 16.0;
uniform float vframes = 4.0;
uniform float col_idx = 0.0;
uniform float row_idx = 0.0;

uniform float normal_strength : hint_range(0.0, 2.0) = 1.05;
uniform float emissive_energy : hint_range(0.0, 8.0) = 2.8;
uniform float rim_strength : hint_range(0.0, 3.0) = 0.85;
uniform float wrap : hint_range(0.0, 1.0) = 0.42;
uniform float toon_bands : hint_range(0.0, 8.0) = 4.0;
uniform float hit_flash : hint_range(0.0, 1.0) = 0.0;
uniform vec4 tint : source_color = vec4(1.0);
uniform vec3 emissive_tint : source_color = vec3(1.0);
uniform float defeat_dissolve : hint_range(0.0, 1.0) = 0.0;
uniform vec3 defeat_glow_col : source_color = vec3(1.0, 0.45, 0.65);

varying vec3 v_emi;

void fragment() {
	vec2 cell_uv = vec2(
		(UV.x + floor(col_idx)) / max(1.0, hframes),
		(UV.y + floor(row_idx)) / max(1.0, vframes)
	);

	vec4 alb = texture(albedo_sheet, cell_uv);
	vec4 emi = texture(emissive_sheet, cell_uv);
	vec3 n_raw = texture(normal_sheet, cell_uv).rgb * 2.0 - 1.0;

	vec3 base_col = alb.rgb * tint.rgb;
	ALBEDO = mix(base_col, vec3(1.0, 0.94, 0.84), hit_flash * 0.45);
	ALPHA = alb.a * tint.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;

	vec3 n_local = normalize(vec3(n_raw.x * normal_strength, n_raw.y * normal_strength, max(0.24, n_raw.z)));
	NORMAL = normalize(mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * n_local);
	if (!FRONT_FACING) {
		NORMAL.xz = -NORMAL.xz;
	}

	v_emi = emi.rgb * emi.a * emissive_tint;
	EMISSION = v_emi * emissive_energy + vec3(1.0, 0.88, 0.72) * hit_flash * 0.30;

	if (defeat_dissolve > 0.001) {
		vec2 tex_dim = vec2(textureSize(albedo_sheet, 0));
		vec2 cell_px = tex_dim / vec2(max(1.0, hframes), max(1.0, vframes));
		vec2 blk = floor(UV * cell_px * 0.5);
		float h_val = fract(sin(dot(blk, vec2(12.9898, 78.233))) * 43758.5453);
		float d_thresh = defeat_dissolve * 1.26 - (1.0 - UV.y) * 0.22;
		if (h_val < d_thresh) {
			discard;
		}
		float rim_band = step(h_val, d_thresh + 0.11);
		float crack_band = (defeat_dissolve > 0.04) ? (1.0 - smoothstep(0.0, 0.045, abs(h_val - (d_thresh + 0.18)))) : 0.0;
		float glow_m = max(rim_band, crack_band * 0.85);
		ALBEDO = mix(ALBEDO, defeat_glow_col, glow_m * 0.88);
		EMISSION += defeat_glow_col * (rim_band * 2.5 + crack_band * 1.8);
	}

	ROUGHNESS = 0.90;
	SPECULAR = 0.10;
}

void light() {
	float ndl = dot(NORMAL, LIGHT);
	float wrapped = clamp((ndl + wrap) / (1.0 + wrap), 0.0, 1.0);

	float lit = wrapped;
	if (toon_bands >= 2.0) {
		lit = floor(wrapped * toon_bands + 0.35) / toon_bands;
		lit = mix(wrapped, lit, 0.55);
	}

	float non_emi = 1.0 - clamp(max(v_emi.r, max(v_emi.g, v_emi.b)), 0.0, 1.0);
	vec3 contrib = lit * ATTENUATION * LIGHT_COLOR / PI * 0.42;
	DIFFUSE_LIGHT = min(DIFFUSE_LIGHT + contrib * non_emi, vec3(0.84));

	float edge = clamp(length(NORMAL.xy) * 1.15, 0.0, 1.0);
	float dir = max(dot(normalize(NORMAL.xy + vec2(1e-4)), normalize(LIGHT.xy + vec2(1e-4))), 0.0);
	float back = clamp(-LIGHT.z, 0.0, 1.0);
	float rim = min(pow(edge, 5.4) * dir * (0.30 + 0.70 * back) * rim_strength, 0.38) * non_emi;
	SPECULAR_LIGHT += rim * ATTENUATION * LIGHT_COLOR / PI * 0.48;
}
