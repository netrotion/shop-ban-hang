// Pixel-PBR 3D World Architecture, Terraces, Cliffs & Bridges Shader (Godot 4.4 Forward+)
// Uses true 32-texel/m World-Space Triplanar Mapping (64px tile = 2.0m -> scale 0.5)
// so EVERY 3D step, cliff face, bridge, pillar & plaza has crisp square pixels with ZERO UV stretch!
shader_type spatial;
render_mode depth_draw_opaque;

uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_enable;
uniform sampler2D normal_tex : hint_normal, filter_nearest, repeat_enable;
uniform float texel_world_scale = 0.5;
uniform float roughness_val : hint_range(0.05, 1.0) = 0.80;
uniform float normal_depth : hint_range(0.0, 2.5) = 1.20;
uniform float damp_strength : hint_range(0.0, 1.0) = 0.55;
uniform float specular_base : hint_range(0.0, 0.6) = 0.20;
uniform bool organic_detile = false;
uniform vec4 tint : source_color = vec4(1.0);

varying vec3 v_world_pos;
varying vec3 v_world_nrm;

float hash12(vec2 p) {
	vec3 p3 = fract(vec3(p.xyx) * 0.1031);
	p3 += dot(p3, p3.yzx + 33.33);
	return fract((p3.x + p3.y) * p3.z);
}

float vnoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(
		mix(hash12(i), hash12(i + vec2(1.0, 0.0)), f.x),
		mix(hash12(i + vec2(0.0, 1.0)), hash12(i + vec2(1.0, 1.0)), f.x),
		f.y
	);
}

void vertex() {
	v_world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	v_world_nrm = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz);
}

void fragment() {
	vec3 an = abs(v_world_nrm);
	vec2 uv;
	if (an.y >= an.x && an.y >= an.z) {
		uv = v_world_pos.xz * texel_world_scale;
	} else if (an.x >= an.z) {
		uv = vec2(v_world_pos.z, -v_world_pos.y) * texel_world_scale;
	} else {
		uv = vec2(v_world_pos.x, -v_world_pos.y) * texel_world_scale;
	}

	vec2 sample_uv = uv;
	float far_calm = 0.0;
	if (organic_detile && an.y > 0.7) {
		// Exact integer-texel phase offsets across broad organic world patches break 4m repeat lines
		// while preserving 100% razor-sharp square 32-texel/m alignment!
		float zone_a = vnoise(v_world_pos.xz * 0.13);
		float zone_b = vnoise(v_world_pos.xz * 0.075 + vec2(5.3, 2.1));
		if (zone_a > 0.56) {
			sample_uv += vec2(0.5, 0.25);
		} else if (zone_b > 0.58) {
			sample_uv += vec2(0.25, 0.625);
		}
		float view_dist = length(VERTEX);
		far_calm = smoothstep(15.0, 44.0, view_dist);
	}

	vec4 c = texture(albedo_tex, sample_uv);
	if (far_calm > 0.001) {
		// Gently soften grazing horizon aliasing beyond 15m so First-Person & Night views never shimmer!
		vec2 d_uv = vec2(1.5) / vec2(textureSize(albedo_tex, 0));
		vec3 avg_c = 0.25 * (
			texture(albedo_tex, sample_uv + vec2(d_uv.x, 0.0)).rgb
			+ texture(albedo_tex, sample_uv - vec2(d_uv.x, 0.0)).rgb
			+ texture(albedo_tex, sample_uv + vec2(0.0, d_uv.y)).rgb
			+ texture(albedo_tex, sample_uv - vec2(0.0, d_uv.y)).rgb
		);
		c.rgb = mix(c.rgb, avg_c, far_calm * 0.78);
	}

	float macro = organic_detile
		? (0.91 + 0.16 * vnoise(v_world_pos.xz * 0.095) + 0.05 * vnoise(v_world_pos.xz * 0.24 + vec2(9.1, 3.4)))
		: (0.88 + 0.20 * vnoise(v_world_pos.xz * 0.18));
	ALBEDO = c.rgb * tint.rgb * macro;
	NORMAL_MAP = texture(normal_tex, sample_uv).rgb;
	NORMAL_MAP_DEPTH = normal_depth * (1.0 - far_calm * 0.80);

	float damp = (an.y > 0.7 && damp_strength > 0.001) ? smoothstep(0.55, 0.84, vnoise(v_world_pos.xz * 0.30 + vec2(4.2, 8.7))) : 0.0;
	ROUGHNESS = mix(roughness_val, 0.22, damp * damp_strength);
	SPECULAR = mix(specular_base, 0.52, damp * damp_strength);
}
