// Swaying Scalloped Alpha-Cutout Foliage Shader (Godot 4.4 Forward+)
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;

uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_disable;
uniform vec4 tint : source_color = vec4(1.0);
uniform float wind_amp : hint_range(0.0, 0.5) = 0.14;
uniform float wind_speed : hint_range(0.0, 6.0) = 2.1;

void vertex() {
	vec3 wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float sway_mask = clamp(1.0 - UV.y, 0.0, 1.0);
	float gust = sin(wp.x * 0.45 + TIME * wind_speed) * 0.72 + sin(wp.x * 1.15 - TIME * wind_speed * 1.6) * 0.28;
	VERTEX.x += gust * wind_amp * sway_mask;
	VERTEX.z += gust * wind_amp * 0.28 * sway_mask;
}

void fragment() {
	vec4 c = texture(albedo_tex, UV);
	ALBEDO = c.rgb * tint.rgb;
	ALPHA = c.a * tint.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 0.88;
	SPECULAR = 0.08;
}
