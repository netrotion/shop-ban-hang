// Faceted 3D Pixel Low-Poly Foliage Shader (Godot 4.4 Forward+)
// Combines crisp 32-texel/m world-triplanar pixel leaf clusters + normal map +
// faceted low-poly top/bottom shading & gentle swaying breeze in 3D space!
shader_type spatial;
render_mode depth_draw_opaque;

uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_enable;
uniform sampler2D normal_tex : hint_normal, filter_nearest, repeat_enable;
uniform float texel_world_scale = 0.50;
uniform float wind_amp : hint_range(0.0, 0.35) = 0.09;
uniform float wind_speed : hint_range(0.2, 5.0) = 1.85;
uniform vec4 tint : source_color = vec4(1.0);
uniform float roughness_val : hint_range(0.2, 1.0) = 0.84;

varying vec3 v_world_pos;
varying vec3 v_world_nrm;

void vertex() {
	vec3 wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float h_factor = clamp((VERTEX.y + 1.0) * 0.5, 0.0, 1.5);
	float wave = sin(TIME * wind_speed + wp.x * 0.55 + wp.z * 0.45);
	float wave2 = cos(TIME * (wind_speed * 0.72) + wp.z * 0.60 - wp.x * 0.30);
	VERTEX.x += wave * wind_amp * h_factor;
	VERTEX.z += wave2 * wind_amp * 0.7 * h_factor;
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

	vec3 tex_c = texture(albedo_tex, uv).rgb;
	// Subtle low-poly facet lighting boost on top-lit facets vs deep cool shadow facets
	float facet_lift = mix(0.84, 1.12, clamp(v_world_nrm.y * 0.5 + 0.5, 0.0, 1.0));
	ALBEDO = tex_c * tint.rgb * facet_lift;
	NORMAL_MAP = texture(normal_tex, uv).rgb;
	NORMAL_MAP_DEPTH = 1.05;
	ROUGHNESS = roughness_val;
	SPECULAR = 0.14;
}
