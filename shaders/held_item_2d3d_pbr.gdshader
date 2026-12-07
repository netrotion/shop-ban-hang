// True 2D3D Pixel-PBR Held Tool, Gripping Hand & Dropped Loot Shader (Godot 4.4 Forward+)
// Supports crisp FILTER_NEAREST spritesheets, true 3D normal-map flipping (flip_x),
// calibrated selective HDR emissive (zero whitewash!), and clamped DIFFUSE_LIGHT.
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;

uniform sampler2D albedo_sheet : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_sheet : filter_nearest, repeat_disable;
uniform sampler2D emissive_sheet : source_color, filter_nearest, repeat_disable;

uniform float hframes = 8.0;
uniform float vframes = 4.0;
uniform float col_idx = 0.0;
uniform float row_idx = 0.0;
uniform bool flip_x = false;

uniform float normal_strength : hint_range(0.0, 2.0) = 1.0;
uniform float emissive_energy : hint_range(0.0, 8.0) = 1.35;
uniform float rim_strength : hint_range(0.0, 3.0) = 0.65;
uniform float wrap : hint_range(0.0, 1.0) = 0.45;
uniform float toon_bands : hint_range(0.0, 8.0) = 4.0;
uniform float ambient_boost : hint_range(0.0, 1.0) = 0.16;
uniform float hit_flash : hint_range(0.0, 1.0) = 0.0;
uniform vec4 tint : source_color = vec4(1.0);

varying vec3 v_emi;

void fragment() {
	float local_u = flip_x ? (1.0 - UV.x) : UV.x;
	vec2 cell_uv = vec2(
		(local_u + floor(col_idx)) / max(1.0, hframes),
		(UV.y + floor(row_idx)) / max(1.0, vframes)
	);

	vec4 alb = texture(albedo_sheet, cell_uv);
	vec4 emi = texture(emissive_sheet, cell_uv);
	vec3 n_raw = texture(normal_sheet, cell_uv).rgb * 2.0 - 1.0;
	if (flip_x) {
		n_raw.x = -n_raw.x;
	}

	vec3 base_col = alb.rgb * tint.rgb;
	ALBEDO = mix(base_col, vec3(1.0, 0.94, 0.84), hit_flash * 0.45);
	ALPHA = alb.a * tint.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;

	vec3 n_local = normalize(vec3(n_raw.x * normal_strength, n_raw.y * normal_strength, max(0.24, n_raw.z)));
	NORMAL = normalize(mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * n_local);
	if (!FRONT_FACING) {
		NORMAL.xz = -NORMAL.xz;
	}

	v_emi = emi.rgb * emi.a;
	EMISSION = v_emi * emissive_energy + ALBEDO * ambient_boost + vec3(1.0, 0.88, 0.72) * hit_flash * 0.30;
	ROUGHNESS = 0.88;
	SPECULAR = 0.12;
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
	float rim = min(pow(edge, 5.4) * dir * (0.30 + 0.70 * back) * rim_strength, 0.35) * non_emi;
	SPECULAR_LIGHT += rim * ATTENUATION * LIGHT_COLOR / PI * 0.45;
}
