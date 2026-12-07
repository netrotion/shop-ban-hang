// Bloom-Safe True 2D3D Banner Picture Canvas Shader (Godot 4.4 Forward+)
// Renders pasted clipboard images, photos, and Vietnamese text memes cleanly inside the ornate
// golden Banner Frame with aspect-ratio fitting, optional HD-2D pixelization, inner bezel AO,
// and clamped paper brightness (<= 0.88 < ACES glow_hdr_threshold 1.02) so white backgrounds NEVER bloom!
shader_type spatial;
render_mode unshaded, cull_back, depth_draw_opaque;

uniform sampler2D banner_tex : source_color, filter_linear_mipmap, repeat_disable;
uniform vec2 img_size = vec2(640.0, 566.0);
uniform vec2 frame_size = vec2(55.0, 48.0);
uniform int fit_mode = 0; // 0 = Contain (keep aspect + mat), 1 = Cover (fill frame)
uniform bool pixel_mode = false;
uniform float pixel_grid = 120.0;
uniform float inner_margin = 0.022;
uniform float paper_brightness : hint_range(0.35, 0.90) = 0.84;
uniform vec3 mat_color : source_color = vec3(0.96, 0.95, 0.92);
uniform vec3 env_tint : source_color = vec3(1.0, 1.0, 1.0);

void fragment() {
	// Map quad UV [0..1] into visible aperture UV inside the slightly overlapping tucked edges
	vec2 vis_uv = (UV - vec2(inner_margin)) / max(vec2(0.001), vec2(1.0 - inner_margin * 2.0));

	float img_ar = max(0.05, img_size.x / max(1.0, img_size.y));
	float frm_ar = max(0.05, frame_size.x / max(1.0, frame_size.y));

	vec2 sample_uv = vis_uv;
	bool in_bounds = true;

	if (fit_mode == 0) {
		// Contain: preserve 100% of image aspect ratio cleanly centered on mat_color
		if (img_ar > frm_ar) {
			float scale_y = img_ar / frm_ar;
			sample_uv.y = (vis_uv.y - 0.5) * scale_y + 0.5;
		} else {
			float scale_x = frm_ar / img_ar;
			sample_uv.x = (vis_uv.x - 0.5) * scale_x + 0.5;
		}
		if (sample_uv.x < 0.0 || sample_uv.x > 1.0 || sample_uv.y < 0.0 || sample_uv.y > 1.0) {
			in_bounds = false;
		}
	} else {
		// Cover: fill entire frame edge-to-edge while keeping aspect ratio
		if (img_ar > frm_ar) {
			float scale_x = frm_ar / img_ar;
			sample_uv.x = (vis_uv.x - 0.5) * scale_x + 0.5;
		} else {
			float scale_y = img_ar / frm_ar;
			sample_uv.y = (vis_uv.y - 0.5) * scale_y + 0.5;
		}
		sample_uv = clamp(sample_uv, vec2(0.001), vec2(0.999));
	}

	vec3 col = mat_color;
	if (in_bounds) {
		vec2 q_uv = sample_uv;
		if (pixel_mode) {
			vec2 grid = vec2(pixel_grid, max(16.0, round(pixel_grid / img_ar)));
			q_uv = (floor(sample_uv * grid) + vec2(0.5)) / grid;
		}
		vec4 tex_s = texture(banner_tex, clamp(q_uv, vec2(0.001), vec2(0.999)));
		col = mix(mat_color, tex_s.rgb, tex_s.a);
		if (pixel_mode) {
			// Gentle 18-level retro color quantization when HD-2D Pixel mode is toggled ON
			col = floor(col * 18.0 + 0.5) / 18.0;
		}
	}

	// Subtle recessed frame-bezel ambient shadow along inner 4 edges so canvas sits naturally inside the golden frame
	vec2 edge_d = min(vis_uv, vec2(1.0) - vis_uv);
	float bezel_ao = smoothstep(0.0, 0.055, min(edge_d.x, edge_d.y));
	float ao_mult = mix(0.84, 1.0, bezel_ao);

	// Clamp strictly <= 0.88 so ACES glow_hdr_threshold (1.02) NEVER blooms pure white backgrounds!
	vec3 final_col = col * env_tint * min(paper_brightness, 0.88) * ao_mult;
	ALBEDO = clamp(final_col, vec3(0.0), vec3(0.90));
}
