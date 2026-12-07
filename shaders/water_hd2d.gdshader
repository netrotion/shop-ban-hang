// Crisp HD-2D Pixel-Rippled 3D Water Shader (Godot 4.4 Forward+)
shader_type spatial;
render_mode blend_mix, depth_draw_opaque, cull_disabled;

uniform vec4 shallow_color : source_color = vec4(0.14, 0.44, 0.56, 0.86);
uniform vec4 deep_color : source_color = vec4(0.07, 0.19, 0.34, 0.94);
uniform vec4 foam_color : source_color = vec4(0.76, 0.94, 0.98, 1.0);

varying vec3 v_world_pos;

float hash12(vec2 p) {
	vec3 p3 = fract(vec3(p.xyx) * 0.1031);
	p3 += dot(p3, p3.yzx + 33.33);
	return fract((p3.x + p3.y) * p3.z);
}

void vertex() {
	v_world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	VERTEX.y += sin(v_world_pos.x * 1.4 + TIME * 2.2) * 0.025 + cos(v_world_pos.z * 1.7 - TIME * 1.8) * 0.02;
}

void fragment() {
	// Snap world XZ to 16-texel/m crisp pixel grid for Octopath water ripples!
	vec2 p = floor(v_world_pos.xz * 12.0) / 12.0;
	float w1 = sin(p.x * 2.4 + TIME * 2.4 + sin(p.y * 1.8));
	float w2 = cos(p.y * 2.9 - TIME * 1.9 + p.x * 0.9);
	float ripple = (w1 + w2) * 0.5;

	float edge = max(abs(UV.x - 0.5) * 2.0, abs(UV.y - 0.5) * 2.0);
	float foam = step(0.84, edge + ripple * 0.06);
	float sparkle = step(0.955, hash12(floor(p * 3.0) + floor(TIME * 2.5)));

	vec3 col = mix(deep_color.rgb, shallow_color.rgb, clamp(0.45 + ripple * 0.25 + edge * 0.4, 0.0, 1.0));
	col = mix(col, foam_color.rgb, foam * 0.65);
	ALBEDO = col;
	EMISSION = foam_color.rgb * sparkle * 0.95;
	ALPHA = mix(deep_color.a, 0.96, foam);
	ROUGHNESS = 0.14;
	SPECULAR = 0.65;
	NORMAL = normalize(vec3(w1 * 0.08, 1.0, w2 * 0.08));
}
