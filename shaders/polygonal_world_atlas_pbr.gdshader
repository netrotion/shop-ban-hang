// Strict Rule-Driven Polygonal World Atlas PBR Shader (Godot 4.4 Forward+)
// Samples padded 48x48 (32px inner + 8px replicated gutter) zero-bleed Dual-Grid Ground
// & 3D Chamfered Polygonal Block atlases at exact 32 texels/m with FILTER_NEAREST + 3D Normal Maps!
shader_type spatial;
render_mode depth_draw_opaque;

uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_tex : hint_normal, filter_nearest, repeat_disable;
uniform bool use_alpha_scissor = false;
uniform float roughness_val : hint_range(0.05, 1.0) = 0.80;
uniform float normal_depth : hint_range(0.0, 2.5) = 1.15;
uniform float specular_base : hint_range(0.0, 0.6) = 0.18;
uniform float macro_strength : hint_range(0.0, 0.25) = 0.08;
uniform vec4 tint : source_color = vec4(1.0);

varying vec3 v_world_pos;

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
}

void fragment() {
	vec4 c = texture(albedo_tex, UV);
	ALPHA = use_alpha_scissor ? c.a : 1.0;
	ALPHA_SCISSOR_THRESHOLD = 0.5;

	float macro = (1.0 - macro_strength) + (macro_strength * 2.0) * vnoise(v_world_pos.xz * 0.14 + vec2(3.7, 1.9));
	ALBEDO = c.rgb * tint.rgb * macro;
	NORMAL_MAP = texture(normal_tex, UV).rgb;
	NORMAL_MAP_DEPTH = normal_depth;
	ROUGHNESS = roughness_val;
	SPECULAR = specular_base;
}
