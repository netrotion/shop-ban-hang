// Crisp Scrolling Pixel Low-Poly Boss Telegraph Dash Lane Shader (Godot 4.4 Forward+)
shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;

uniform sampler2D lane_tex : source_color, filter_nearest, repeat_enable;
uniform vec4 tint_color : source_color = vec4(1.0, 0.34, 0.42, 1.0);
uniform float tile_v = 6.0;
uniform float scroll_speed = 3.2;
uniform float energy : hint_range(0.5, 3.0) = 1.45;

void fragment() {
	vec2 uv_t = vec2(UV.x, UV.y * tile_v - TIME * scroll_speed);
	vec4 s = texture(lane_tex, uv_t);
	if (s.a < 0.35) {
		discard;
	}
	float pulse = 0.88 + 0.16 * step(0.0, sin(TIME * 14.0));
	ALBEDO = s.rgb * tint_color.rgb * energy * pulse;
	ALPHA = s.a * tint_color.a;
}
