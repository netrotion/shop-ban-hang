// 3D Faceted Low-Poly Pixel Crescent Slash VFX Shader (Godot 4.4 Forward+)
shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_opaque;

uniform sampler2D facet_tex : source_color, filter_nearest, repeat_enable;
uniform vec4 core_color : source_color = vec4(0.95, 0.99, 1.0, 1.0);
uniform vec4 glow_color : source_color = vec4(0.38, 0.88, 1.0, 1.0);
uniform float progress : hint_range(0.0, 1.0) = 0.5;
uniform float energy : hint_range(0.0, 4.0) = 1.50;

void fragment() {
	vec2 puv = floor(UV * 16.0) / 16.0;
	float tex_luma = texture(facet_tex, puv * 1.5 + vec2(progress * 0.4, 0.0)).r;
	float fade = sin(clamp(progress, 0.0, 1.0) * 3.14159265);
	float step_fade = floor(fade * 5.0 + 0.5) / 5.0;

	if (step_fade < 0.18) {
		discard;
	}

	vec3 base_c = mix(glow_color.rgb * 0.65, glow_color.rgb, tex_luma);
	vec3 hi_c = mix(base_c, core_color.rgb, step(0.76, tex_luma));
	ALBEDO = hi_c * energy;
	ALPHA = clamp(step_fade + 0.20, 0.0, 1.0);
}
