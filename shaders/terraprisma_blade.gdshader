// True 2D3D Wuxia + Terraria Prismatic Flying Sword Shader (Godot 4.4 Forward+)
// - 8x4 (32-frame) animated Pixel-PBR Celestial Jian with 3D view-space normal lighting
// - Subtle silk-tassel vertex breeze sway on lower pommel region (row 0/1)
// - Travelling Prismatic Iridescent Shimmer gliding diagonally across the crystal fuller
// - Seamless 4x4 Bayer Pixel-Dithered Alpha Dissolution for Kiếm Ảnh (ghost afterimages) with zero depth-sort pop!
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;

uniform sampler2D albedo_sheet : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_sheet : filter_nearest, repeat_disable;
uniform sampler2D emissive_sheet : source_color, filter_nearest, repeat_disable;

uniform float hframes = 8.0;
uniform float vframes = 4.0;
uniform float col_idx = 0.0;
uniform float row_idx = 0.0;

uniform vec4 tint : source_color = vec4(1.0);
uniform vec4 emissive_tint : source_color = vec4(1.0);
uniform float emissive_energy : hint_range(0.0, 4.0) = 1.42;
uniform float normal_strength : hint_range(0.0, 2.0) = 1.0;
uniform float shimmer_phase = 0.0;
uniform float is_ghost : hint_range(0.0, 1.0) = 0.0;

varying vec3 v_emi;
varying vec2 v_local_uv;

float bayer4x4(vec2 p) {
	int x = int(mod(floor(p.x), 4.0));
	int y = int(mod(floor(p.y), 4.0));
	int idx = y * 4 + x;
	const float m[16] = float[16](
		0.0,  8.0,  2.0, 10.0,
		12.0, 4.0, 14.0,  6.0,
		3.0, 11.0,  1.0,  9.0,
		15.0, 7.0, 13.0,  5.0
	);
	return (m[idx] + 0.5) / 16.0;
}

void vertex() {
	v_local_uv = UV;
	// Delicate Wuxia silk-breeze sway on lower pommel tassels (only on upright hover/thrust rows!)
	if (row_idx < 1.5 && is_ghost < 0.5) {
		float tassel_w = smoothstep(0.58, 0.96, UV.y);
		float flutter = sin(TIME * 9.5 + shimmer_phase * 2.4 + UV.y * 8.0) * 0.055 * tassel_w;
		VERTEX.x += flutter;
	}
}

void fragment() {
	vec2 cell_uv = vec2(
		(UV.x + floor(col_idx)) / max(1.0, hframes),
		(UV.y + floor(row_idx)) / max(1.0, vframes)
	);

	vec4 alb = texture(albedo_sheet, cell_uv);
	vec4 emi = texture(emissive_sheet, cell_uv);
	vec3 n_raw = texture(normal_sheet, cell_uv).rgb * 2.0 - 1.0;

	if (is_ghost >= 0.5) {
		// Smooth 4x4 Bayer pixel-dithered fade so Kiếm Ảnh dissolves into starlight dust instead of popping!
		float eff_a = alb.a * tint.a;
		if (eff_a < 0.04 || eff_a <= bayer4x4(FRAGCOORD.xy)) {
			discard;
		}
		ALBEDO = mix(alb.rgb * tint.rgb, tint.rgb, 0.45);
		ALPHA = 1.0;
		v_emi = emi.rgb * emi.a;
		EMISSION = (tint.rgb * 0.62 + v_emi * emissive_tint.rgb * 0.72) * emissive_energy;
		ROUGHNESS = 0.90;
		SPECULAR = 0.06;
	} else {
		if (alb.a < 0.42) {
			discard;
		}
		// Keep warm gold crossguard accents distinguishable while crystal blade & silk take vivid rainbow hue!
		float sat_gold = clamp((alb.r - alb.b) * 2.4, 0.0, 1.0);
		vec3 tinted_body = alb.rgb * mix(tint.rgb, vec3(1.0, 0.95, 0.84), sat_gold * 0.68);
		// Travelling diagonal prismatic crystal sheen ("Ánh Xà Cừ Lăng Kính")
		float diag = v_local_uv.y * 5.2 - v_local_uv.x * 2.2 - shimmer_phase * 4.2;
		float sheen = smoothstep(0.76, 0.96, 0.5 + 0.5 * sin(diag)) * (1.0 - sat_gold);
		ALBEDO = mix(tinted_body, vec3(0.98, 0.99, 1.0), sheen * 0.24);
		ALPHA = 1.0;

		vec3 n_local = normalize(vec3(n_raw.x * normal_strength, n_raw.y * normal_strength, max(0.24, n_raw.z)));
		NORMAL = normalize(mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * n_local);
		if (!FRONT_FACING) {
			NORMAL.xz = -NORMAL.xz;
		}

		v_emi = emi.rgb * emi.a;
		EMISSION = v_emi * emissive_tint.rgb * emissive_energy + ALBEDO * (0.36 + sheen * 0.22);
		ROUGHNESS = 0.82;
		SPECULAR = 0.16;
	}
}

void light() {
	if (is_ghost >= 0.5) {
		DIFFUSE_LIGHT = vec3(0.0);
	} else {
		float ndl = dot(NORMAL, LIGHT);
		float wrapped = clamp((ndl + 0.45) / 1.45, 0.0, 1.0);
		float lit = floor(wrapped * 4.0 + 0.35) / 4.0;
		lit = mix(wrapped, lit, 0.55);
		float non_emi = 1.0 - clamp(max(v_emi.r, max(v_emi.g, v_emi.b)), 0.0, 1.0);
		vec3 contrib = lit * ATTENUATION * LIGHT_COLOR / PI * 0.44;
		DIFFUSE_LIGHT = min(DIFFUSE_LIGHT + contrib * non_emi, vec3(0.88));
	}
}
