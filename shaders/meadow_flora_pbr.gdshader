// True 32-texels/m HD-2D Y-Billboard Meadow Grass & Wildflowers Shader (Godot 4.4 Forward+)
// Samples padded 4x2 lineless botanical atlas (160x80 = 40x40 slots with 32x32 inner art + 4px gutter)
// via MultiMesh INSTANCE_CUSTOM = vec4(col_idx / 4.0, row_idx / 2.0, wind_phase, shade_tint) in 1 draw call!
shader_type spatial;
render_mode depth_draw_opaque, cull_disabled, skip_vertex_transform;

uniform sampler2D albedo_atlas : source_color, filter_nearest, repeat_disable;
uniform sampler2D normal_atlas : hint_normal, filter_nearest, repeat_disable;
uniform float wind_amp : hint_range(0.0, 0.20) = 0.045;
uniform float wind_speed : hint_range(0.2, 5.0) = 1.65;
uniform vec3 ground_root_tint : source_color = vec3(0.22, 0.45, 0.29);

varying vec4 v_custom;
varying float v_flip;
varying float v_cam_dist;

void vertex() {
	v_custom = INSTANCE_CUSTOM;
	v_flip = (fract(INSTANCE_CUSTOM.b * 13.37 + 0.17) > 0.5) ? -1.0 : 1.0;

	// Instance world origin and scale (MultiMesh uses pure translation + scale)
	vec3 wp = (MODEL_MATRIX * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
	float sx = length(MODEL_MATRIX[0].xyz);
	float sy = length(MODEL_MATRIX[1].xyz);

	// Horizontal camera-facing Y-billboard basis (zero X-cross seams across 360° orbit & 3 camera modes!)
	vec3 cam_r = vec3(INV_VIEW_MATRIX[0].x, 0.0, INV_VIEW_MATRIX[0].z);
	float r_len = length(cam_r);
	cam_r = (r_len > 0.001) ? (cam_r / r_len) : vec3(1.0, 0.0, 0.0);

	vec3 cam_back = vec3(INV_VIEW_MATRIX[2].x, 0.0, INV_VIEW_MATRIX[2].z);
	float b_len = length(cam_back);
	cam_back = (b_len > 0.001) ? (cam_back / b_len) : vec3(0.0, 0.0, 1.0);

	// Smooth horizon calm sink beyond 28m..52m so distant First-Person/TPS skyline stays painterly & quiet!
	float cam_dist = distance(wp, INV_VIEW_MATRIX[3].xyz);
	v_cam_dist = cam_dist;
	float dist_h = 1.0 - smoothstep(28.0, 52.0, cam_dist) * 0.62;

	// Pin roots strictly at UV.y = 1.0 (VERTEX.y = 0.0), sway foliage & blossom tips softly!
	float sway_w = clamp(1.0 - UV.y, 0.0, 1.0);
	sway_w = sway_w * sway_w;
	float ph = INSTANCE_CUSTOM.b * 6.2831853;
	float gust = sin(TIME * wind_speed + ph + wp.x * 0.24 + wp.z * 0.20);
	float gust2 = cos(TIME * (wind_speed * 0.72) + ph * 1.3 - wp.z * 0.22);
	vec3 wind_off = cam_r * (gust * wind_amp * sway_w) + cam_back * (gust2 * wind_amp * 0.50 * sway_w);

	// Subtle 12-deg tilt toward sky so high 3/4 tilt-shift camera sees lush full blossoms!
	float h_y = VERTEX.y * sy * dist_h;
	vec3 world_pos = wp + cam_r * (VERTEX.x * sx) + vec3(0.0, h_y, 0.0) + cam_back * (h_y * 0.20) + wind_off;

	VERTEX = (VIEW_MATRIX * vec4(world_pos, 1.0)).xyz;
	// Match upward meadow-turf normal so sunlight, moon & torches bathe flora identically to the ground beneath!
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 1.0, 0.0, 0.0)).xyz);
}

void fragment() {
	float col = floor(clamp(v_custom.r * 4.0 + 0.01, 0.0, 3.0));
	float row = floor(clamp(v_custom.g * 2.0 + 0.01, 0.0, 1.0));
	vec2 local_uv = clamp(UV, vec2(0.002), vec2(0.998));
	if (v_flip < 0.0) {
		local_uv.x = 1.0 - local_uv.x;
	}
	vec2 atlas_uv = (vec2(col, row) * 40.0 + vec2(4.0) + local_uv * 32.0) / vec2(160.0, 80.0);

	vec4 tex = texture(albedo_atlas, atlas_uv);
	ALPHA = tex.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;

	// Seamless Ground-Root Color Fusion: melt bottom 20% of leaves into the sunlit meadow turf (zero dark cut line!)
	float root_blend = smoothstep(0.76, 0.99, local_uv.y);
	float tip_lift = mix(0.97, 1.05, clamp(1.0 - local_uv.y, 0.0, 1.0));
	float inst_tint = mix(0.95, 1.05, v_custom.a);
	float far_soft = smoothstep(26.0, 48.0, v_cam_dist);
	vec3 col_rooted = mix(tex.rgb * tip_lift * inst_tint, ground_root_tint, root_blend * 0.36);
	ALBEDO = mix(col_rooted, mix(col_rooted, ground_root_tint, 0.42), far_soft);
	BACKLIGHT = ALBEDO * 0.18;

	ROUGHNESS = 0.93;
	SPECULAR = 0.04;
}
