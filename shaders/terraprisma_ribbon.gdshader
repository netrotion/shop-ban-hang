// Pixel-Art 3D Wuxia Silk Sword-Qi Ribbon Trail Shader ("Dải Lụa Kiếm Khí Lưu Quang Đuôi Én")
// Renders all 13 fluttering rainbow silk sword-trails in 1 batched ImmediateMesh draw call!
shader_type spatial;
render_mode unshaded, cull_disabled, blend_mix, depth_draw_never;

uniform float ribbon_energy : hint_range(0.5, 2.2) = 1.12;

void fragment() {
	// Crisp quantized pixel-art silk ribbon lattice (56 segments along length x 9 pixel bands across width)
	vec2 puv = floor(UV * vec2(56.0, 9.0)) / vec2(56.0, 9.0);
	float t_len = clamp(puv.x, 0.0, 1.0); // 0.0 = sword hilt/blade head, 1.0 = trailing swallowtail tip
	float d_mid = abs(puv.y - 0.5) * 2.0; // 0.0 = center spine, 1.0 = silk edge

	// Gently undulating edge scallop so the silk sash flutters organically in the breeze
	float ripple = sin(t_len * 22.0 - TIME * 15.0) * 0.08 + sin(t_len * 9.0 - TIME * 7.5) * 0.06;
	float edge_lim = clamp(1.0 - t_len * 0.24 + ripple, 0.30, 1.0);
	if (d_mid > edge_lim) {
		discard;
	}

	// Swallowtail split notch ("Đuôi Lụa Én Phấp Phới") at the trailing 32% of each ribbon!
	if (t_len > 0.66) {
		float notch = (t_len - 0.66) / 0.34 * 0.72;
		if (d_mid < notch) {
			discard;
		}
	}

	// Luminous white-gold center qi thread + flowing pixel energy bands + delicate silk edge highlight
	float core_mask = step(d_mid, 0.18 * (1.0 - t_len * 0.60)) * step(t_len, 0.66);
	float rim_mask = step(edge_lim - 0.18, d_mid);
	float qi_wave = 0.5 + 0.5 * sin(t_len * 18.0 - TIME * 16.0);
	float q_wave = floor(qi_wave * 3.0) / 3.0;

	vec3 silk_col = COLOR.rgb * (0.82 + 0.24 * q_wave);
	silk_col = mix(silk_col, mix(COLOR.rgb, vec3(1.0, 0.99, 0.96), 0.52), core_mask);
	silk_col = mix(silk_col, min(COLOR.rgb * 1.18 + vec3(0.10), vec3(1.0)), rim_mask * 0.36);

	float head_fade = smoothstep(0.0, 0.05, t_len);
	float tail_fade = pow(clamp(1.0 - t_len, 0.0, 1.0), 0.78);
	float band_alpha = (0.56 + 0.28 * core_mask + 0.14 * rim_mask) * head_fade * tail_fade * COLOR.a;
	float q_alpha = floor(band_alpha * 6.0 + 0.5) / 6.0;
	if (q_alpha < 0.06) {
		discard;
	}

	ALBEDO = silk_col * ribbon_energy;
	ALPHA = clamp(q_alpha, 0.0, 0.84);
}
