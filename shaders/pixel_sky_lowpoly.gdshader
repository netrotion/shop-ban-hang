// Masterpiece HD-2D / Terraria-Inspired Pixel Sky Shader:
// - 4-stop velvety pixel-dithered sky gradient (zero coarse checkerboard banding!)
// - Radial solar/lunar atmospheric scattering & subtle crepuscular rays
// - 2-layer perspective-foreshortened pixel cumulus & cirrus cloud decks (self-shadowed 4-tone + silver lining)
// - Diagonal Aether Milky Way / Aurora Nebula + 3-tier crisp pixel stars (+ diamond glints & shooting star)
// - Radiant Sun / Cratered Luminous Moon / Crimson Eclipse Blood-Moon aligned with LIGHT0_DIRECTION
// - 3-layer seamless 360° parallax mountain peaks, highland spires & pine-ridge horizon silhouettes
shader_type sky;

uniform vec3 sky_zenith : source_color = vec3(0.08, 0.14, 0.32);
uniform vec3 sky_upper : source_color = vec3(0.18, 0.34, 0.62);
uniform vec3 sky_mid : source_color = vec3(0.36, 0.62, 0.86);
uniform vec3 sky_horizon : source_color = vec3(0.76, 0.89, 0.98);
uniform vec3 horizon_glow : source_color = vec3(1.0, 0.90, 0.72);
uniform vec3 ground_horizon : source_color = vec3(0.16, 0.24, 0.34);
uniform vec3 ground_bottom : source_color = vec3(0.05, 0.06, 0.11);

uniform vec3 cloud_lit : source_color = vec3(1.0, 0.99, 0.96);
uniform vec3 cloud_mid : source_color = vec3(0.84, 0.89, 0.98);
uniform vec3 cloud_shadow : source_color = vec3(0.55, 0.65, 0.84);

uniform vec3 mountain_far : source_color = vec3(0.45, 0.64, 0.84);
uniform vec3 mountain_mid : source_color = vec3(0.28, 0.45, 0.66);
uniform vec3 mountain_near : source_color = vec3(0.14, 0.28, 0.40);

uniform vec3 sun_tint : source_color = vec3(1.0, 0.94, 0.80);
uniform float star_intensity : hint_range(0.0, 1.0) = 0.0;
uniform float nebula_intensity : hint_range(0.0, 1.0) = 0.0;
uniform float cloud_coverage : hint_range(0.0, 1.0) = 0.56;
uniform float is_blood_moon : hint_range(0.0, 1.0) = 0.0;
uniform float boss_atmo : hint_range(0.0, 1.0) = 0.0;
uniform vec3 boss_nebula_a : source_color = vec3(0.74, 0.16, 0.34);
uniform vec3 boss_nebula_b : source_color = vec3(0.95, 0.32, 0.42);
uniform vec3 boss_disc_hi : source_color = vec3(1.0, 0.34, 0.40);
uniform vec3 boss_disc_lo : source_color = vec3(0.48, 0.08, 0.16);
uniform float time_mode : hint_range(0.0, 2.0) = 1.0;

float hash12(vec2 p) {
	vec3 p3 = fract(vec3(p.xyx) * 0.1031);
	p3 += dot(p3, p3.yzx + 33.33);
	return fract((p3.x + p3.y) * p3.z);
}

float vnoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	vec2 u = f * f * (3.0 - 2.0 * f);
	float a = hash12(i);
	float b = hash12(i + vec2(1.0, 0.0));
	float c = hash12(i + vec2(0.0, 1.0));
	float d = hash12(i + vec2(1.0, 1.0));
	return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}

float fbm4(vec2 p) {
	float v = 0.0;
	float amp = 0.52;
	mat2 rot = mat2(vec2(0.80, -0.60), vec2(0.60, 0.80));
	for (int i = 0; i < 4; i++) {
		v += amp * vnoise(p);
		p = rot * p * 2.05 + vec2(17.3, 9.2);
		amp *= 0.50;
	}
	return v;
}

// Seamless 360-degree periodic cellular billowing puff-dome noise (rounded cauliflower cloud lobes with crisp valleys!)
float puff_noise(vec2 p, float per_x) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	float min_d = 1.45;
	for (int dy = -1; dy <= 1; dy++) {
		for (int dx = -1; dx <= 1; dx++) {
			vec2 nb = vec2(float(dx), float(dy));
			vec2 cid = vec2(mod(i.x + nb.x + per_x, per_x), i.y + nb.y);
			float h1 = hash12(cid);
			float h2 = hash12(cid + vec2(37.1, 17.9));
			vec2 pt = nb + vec2(0.18 + h1 * 0.64, 0.18 + h2 * 0.64) - f;
			float d = length(pt);
			min_d = min(min_d, d);
		}
	}
	return clamp(1.0 - min_d * 1.05, 0.0, 1.0);
}

float puff_fbm(vec2 p, float per_x) {
	float p1 = puff_noise(p, per_x);
	float p2 = puff_noise(p * 2.0 + vec2(5.0, 2.3), per_x * 2.0);
	float p3 = puff_noise(p * 4.0 + vec2(11.0, 4.7), per_x * 4.0);
	return clamp(p1 * 0.58 + p2 * 0.28 + p3 * 0.14, 0.0, 1.0);
}

float bayer4x4(vec2 cell) {
	int x = int(mod(cell.x, 4.0));
	int y = int(mod(cell.y, 4.0));
	int idx = y * 4 + x;
	const float m[16] = float[16](
		0.0,  8.0,  2.0, 10.0,
		12.0, 4.0, 14.0,  6.0,
		3.0, 11.0,  1.0,  9.0,
		15.0, 7.0, 13.0,  5.0
	);
	return (m[idx] + 0.5) / 16.0;
}

// Seamless 360-degree mountain ridge harmonic height generators
float ridge_far(float az) {
	float h = 0.068;
	h += 0.036 * abs(sin(az * 2.0 + 0.65));
	h += 0.024 * sin(az * 5.0 - 1.15);
	h += 0.015 * abs(cos(az * 7.0 + 2.1));
	h += 0.009 * sin(az * 13.0 + 0.4);
	h += 0.005 * cos(az * 23.0 - 0.8);
	return max(0.022, h);
}

float ridge_mid(float az) {
	float h = 0.044;
	h += 0.022 * sin(az * 3.0 + 2.2);
	h += 0.016 * abs(sin(az * 6.0 - 0.5));
	h += 0.010 * cos(az * 11.0 + 1.3);
	h += 0.006 * sin(az * 19.0 - 2.0);
	return max(0.012, h);
}

float ridge_near(float az) {
	float h = 0.022;
	h += 0.012 * sin(az * 4.0 - 0.9);
	h += 0.008 * cos(az * 9.0 + 0.7);
	// Crisp distant conifer / pine canopy tips along the near horizon!
	float pine = pow(abs(sin(az * 42.0 + sin(az * 7.0) * 1.4)), 2.2) * 0.0085;
	return max(0.004, h + pine);
}

void sky() {
	vec3 dir = normalize(EYEDIR);
	float az = atan(dir.x, dir.z);
	float el = asin(clamp(dir.y, -1.0, 1.0));

	// Crisp fine pixel-art angular grid (~540 texels/rad -> razor-sharp HD-2D sky in both 1st & 3rd person!)
	float res = 540.0;
	vec2 pix_cell = floor(vec2(az, el) * res);
	float q_az = (pix_cell.x + 0.5) / res;
	float q_el = (pix_cell.y + 0.5) / res;
	float q_y = sin(q_el);
	vec3 q_dir = normalize(vec3(sin(q_az) * cos(q_el), q_y, cos(q_az) * cos(q_el)));

	float dither = (bayer4x4(pix_cell) - 0.5) * 0.022;
	vec3 sdir = normalize(LIGHT0_DIRECTION);
	float sun_dot = max(dot(q_dir, sdir), 0.0);

	float boss_w = max(is_blood_moon, boss_atmo);

	vec3 col;
	if (q_y >= -0.02) {
		// 1. Rich 4-Stop Velvety Pixel-Art Sky Gradient (28 silky quantized bands)
		float elev_t = clamp(pow(max(q_y, 0.0), 0.72) + dither, 0.0, 1.0);
		float s_t = floor(elev_t * 28.0) / 28.0;
		if (s_t < 0.24) {
			col = mix(sky_horizon, sky_mid, s_t / 0.24);
		} else if (s_t < 0.58) {
			col = mix(sky_mid, sky_upper, (s_t - 0.24) / 0.34);
		} else {
			col = mix(sky_upper, sky_zenith, (s_t - 0.58) / 0.42);
		}

		// Warm solar / cool lunar atmospheric scattering glow near sun/moon & horizon band
		float hor_band = exp(-max(q_y, 0.0) * 7.2);
		float scatter = pow(sun_dot, 5.0) * 0.26 + pow(sun_dot, 22.0) * 0.24;
		col += horizon_glow * (hor_band * 0.10 + scatter * (0.24 + 0.30 * hor_band));

		// Subtle crepuscular sun-ray fans during Morning, Golden Dusk & Luminous Daytime Boss Domains
		if (time_mode < 1.5 && boss_w < 0.4 && q_y > 0.0 && sun_dot > 0.35) {
			vec3 up_ref = vec3(0.0, 1.0, 0.0);
			vec3 r_s = normalize(cross(up_ref, sdir));
			vec3 u_s = normalize(cross(sdir, r_s));
			float ray_ang = atan(dot(q_dir, u_s), dot(q_dir, r_s));
			float rays = pow(0.5 + 0.5 * sin(ray_ang * 10.0 + TIME * 0.08), 4.0);
			col += horizon_glow * rays * pow(sun_dot, 4.0) * 0.14;
		}

		// 2. Diagonal Aether Milky Way / Aurora Nebula Ribbon (Night, Twilight & Blood Moon)
		if (nebula_intensity > 0.01 && q_y > 0.04) {
			vec3 gal_n = normalize(vec3(0.52, 0.74, -0.42));
			float gal_lat = dot(q_dir, gal_n);
			float band_mask = exp(-gal_lat * gal_lat * 14.0) * smoothstep(0.04, 0.26, q_y);
			vec2 neb_uv = vec2(dot(q_dir, normalize(vec3(-0.78, 0.42, 0.46))), gal_lat) * 4.2;
			float n1 = fbm4(neb_uv + vec2(0.0, TIME * 0.006));
			float n2 = fbm4(neb_uv * 2.1 + vec2(3.4, -1.8));
			float wisp = smoothstep(0.34, 0.78, n1) * (0.65 + 0.35 * n2);
			vec3 neb_a = mix(vec3(0.18, 0.54, 0.88), boss_nebula_a, boss_w);
			vec3 neb_b = mix(vec3(0.46, 0.30, 0.86), boss_nebula_b, boss_w);
			vec3 neb_col = mix(neb_a, neb_b, smoothstep(0.28, 0.72, n2));
			// Pixel-stepped aurora/nebula luminescence
			float q_wisp = floor(wisp * 6.0) / 6.0;
			col += neb_col * (band_mask * q_wisp * nebula_intensity * 0.46);
		}

		// 3. 3-Tier Crisp Pixel Stars (Tiny colored dust + Rare pulsing '+' diamond glints + Shooting Star!)
		if (star_intensity > 0.01 && q_y > 0.06) {
			// Equal-area azimuth scaling so stars stay crisp squares at all elevations!
			float az_scale = max(64.0, floor(460.0 * cos(q_el)));
			vec2 star_cell = vec2(floor(az * az_scale / 6.2831853 * 6.2831853), floor(el * 460.0));
			float sh = hash12(star_cell);
			float elev_fade = smoothstep(0.06, 0.28, q_y);

			// Tier 1: Delicate twinkling 1-pixel stardust
			if (sh > 0.986) {
				float tw = 0.58 + 0.42 * sin(TIME * (1.8 + fract(sh * 91.0) * 3.0) + sh * 140.0);
				float tint_r = fract(sh * 53.7);
				vec3 sc = (tint_r < 0.33) ? vec3(0.76, 0.90, 1.0) : ((tint_r < 0.66) ? vec3(1.0, 0.95, 0.80) : vec3(0.96, 0.82, 1.0));
				vec3 boss_star_tint = mix(boss_nebula_b, vec3(1.0, 0.96, 0.94), 0.35);
				sc = mix(sc, boss_star_tint, boss_w * 0.65);
				col = mix(col, sc * (0.95 + 0.35 * tw), star_intensity * elev_fade * (0.55 + 0.45 * tw));
			}

			// Tier 2: Rare 4-point '+' Pixel Diamond Sparkle Stars
			vec2 big_grid = floor(vec2(az, el) * 48.0);
			vec2 big_f = fract(vec2(az, el) * 48.0) - 0.5;
			float bh = hash12(big_grid + vec2(41.2, 19.7));
			if (bh > 0.955) {
				vec2 off = (vec2(fract(bh * 17.3), fract(bh * 31.9)) - 0.5) * 0.45;
				vec2 d_px = abs(big_f - off) * 8.0;
				float cross_shape = max(
					step(d_px.x, 0.55) * step(d_px.y, 1.85),
					step(d_px.y, 0.55) * step(d_px.x, 1.85)
				);
				if (cross_shape > 0.5) {
					float pulse = 0.65 + 0.35 * sin(TIME * 2.4 + bh * 90.0);
					float core = step(d_px.x + d_px.y, 0.85);
					vec3 bc = mix(vec3(0.72, 0.92, 1.0), vec3(1.0, 0.98, 0.92), core);
					vec3 boss_big_tint = mix(boss_disc_hi, vec3(1.0, 0.96, 0.92), 0.25);
					bc = mix(bc, boss_big_tint, boss_w * 0.70);
					col = mix(col, bc * (1.18 * pulse), star_intensity * elev_fade);
				}
			}

			// Tier 3: Occasional subtle shooting star gliding across high night sky
			float cyc = fract(TIME * 0.085);
			if (cyc < 0.16 && star_intensity > 0.45) {
				float u_s = cyc / 0.16;
				float meteor_az = -0.65 + u_s * 0.52;
				float meteor_el = 0.58 - u_s * 0.22;
				vec2 md = vec2(q_az - meteor_az, q_el - meteor_el);
				vec2 mdir = normalize(vec2(0.52, -0.22));
				float along = dot(md, mdir);
				float perp = abs(dot(md, vec2(-mdir.y, mdir.x)));
				if (along < 0.0 && along > -0.14 && perp < 0.0038) {
					float tail = (1.0 - abs(along) / 0.14) * sin(u_s * 3.14159);
					col += vec3(0.88, 0.96, 1.0) * tail * 1.15 * star_intensity;
				}
			}
		}

		// 4. Detailed Pixel Sun / Cratered Moon / Crimson Eclipse Blood-Moon
		if (sdir.y > -0.10) {
			vec3 up_ref = vec3(0.0, 1.0, 0.0);
			vec3 right_s = normalize(cross(up_ref, sdir));
			vec3 up_s = normalize(cross(sdir, right_s));
			float ang_x = dot(dir, right_s);
			float ang_y = dot(dir, up_s);
			float ang_f = dot(dir, sdir);
			if (ang_f > 0.75) {
				vec2 q_sun = floor(vec2(ang_x, ang_y) * 320.0) / 320.0;
				float r_disc = length(q_sun);
				float disc_rad = mix(0.064, 0.082, max(boss_w, step(1.5, time_mode) * 0.55));

				// Outer luminous halo rings (stepped pixel glow)
				if (r_disc < disc_rad * 2.15 && r_disc >= disc_rad) {
					float halo = 1.0 - (r_disc - disc_rad) / (disc_rad * 1.15);
					float q_halo = floor(pow(halo, 1.8) * 5.0) / 5.0;
					vec3 h_col = mix(sun_tint, boss_disc_hi, boss_w);
					col += h_col * q_halo * mix(0.45, 0.64, boss_w);
				}

				if (r_disc < disc_rad) {
					if (time_mode > 1.5 || boss_w > 0.35) {
						// Detailed Pixel-Art Moon / Custom Boss Celestial Disc (Blood-Moon, Eclipse, Cosmic Sun, Witching Moon!)
						vec2 m_uv = q_sun / disc_rad;
						float rim_shade = smoothstep(1.0, 0.55, r_disc / disc_rad);
						float cr1 = smoothstep(0.28, 0.14, length(m_uv - vec2(-0.28, 0.22)));
						float cr2 = smoothstep(0.24, 0.10, length(m_uv - vec2(0.32, -0.16)));
						float cr3 = smoothstep(0.18, 0.08, length(m_uv - vec2(-0.08, -0.34)));
						float cr4 = smoothstep(0.16, 0.06, length(m_uv - vec2(0.14, 0.38)));
						float maria = clamp(cr1 * 0.65 + cr2 * 0.55 + cr3 * 0.50 + cr4 * 0.40, 0.0, 0.85);
						vec3 moon_hi = mix(vec3(0.95, 0.98, 1.0) * 1.32, boss_disc_hi * 1.44, boss_w);
						vec3 moon_lo = mix(vec3(0.58, 0.70, 0.92), boss_disc_lo, boss_w);
						col = mix(moon_hi, moon_lo, maria * 0.58 + (1.0 - rim_shade) * 0.30);
						// Bright celestial corona rim
						if (r_disc > disc_rad * 0.86) {
							vec3 rim_boss = mix(boss_disc_hi, boss_nebula_b, 0.35) * 1.32;
							col = mix(col, mix(vec3(0.84, 0.95, 1.0) * 1.15, rim_boss, boss_w), 0.55);
						}
					} else {
						// Radiant Stepped Pixel Sun with brilliant core & warm golden corona ring
						vec3 sun_core = sun_tint * 1.48 + vec3(0.16, 0.14, 0.08);
						vec3 sun_rim = mix(sun_tint, horizon_glow, 0.5) * 1.15;
						col = (r_disc < disc_rad * 0.68) ? sun_core : sun_rim;
					}
				}
			}
		}

		// 5. Distant Horizon Cellular Cumulus Shelf & High Wispy Cirrus Veil (complements 2-tier 3D pixel cloud cards!)
		if (q_y > 0.035 && cloud_coverage > 0.05) {
			vec2 sky_plane = q_dir.xz / (q_y + 0.20);
			vec2 q_plane = floor(sky_plane * 42.0) / 42.0;

			// 5a. Delicate high-altitude wind-streaked pixel cirrus wisps (never washes out sky!)
			if (q_y > 0.14) {
				float cir_fade = smoothstep(0.14, 0.30, q_y) * smoothstep(0.92, 0.45, q_y);
				vec2 cir_uv = q_plane * vec2(0.45, 1.35) + vec2(TIME * 0.006, -TIME * 0.002);
				float cir_n = fbm4(cir_uv + vec2(4.2, 1.7));
				float cir_step = floor(smoothstep(0.66, 0.86, cir_n) * 3.0) / 3.0;
				col = mix(col, mix(cloud_mid, cloud_lit, 0.72), cir_step * cir_fade * 0.28);
			}

			// 5b. Distant Horizon Billowing Cumulus Shelf (100% seamless 360°, tucked gently above mountain silhouettes!)
			if (q_y < 0.32) {
				float per_x = 24.0;
				float bank_az = mod((q_az / 6.2831853 + 0.5) * per_x + TIME * 0.025, per_x);
				float bank_el = (q_y - 0.055) * 9.5;
				vec2 bank_uv = vec2(bank_az, bank_el);
				// Asymmetric profile: flatter lifted-condensation base, rounded cauliflower billows rising above!
				float base_cut = smoothstep(0.035, 0.095, q_y);
				float top_env = smoothstep(0.30, 0.10, q_y);
				float p_main = puff_fbm(bank_uv, per_x);
				float p_fine = puff_noise(bank_uv * 2.0 + vec2(8.0, 1.9), per_x * 2.0);
				float density = (p_main * 0.74 + p_fine * 0.26) * (0.45 + 0.55 * top_env);
				float thresh = mix(0.68, 0.48, cloud_coverage);
				if (density > thresh) {
					float thickness = clamp((density - thresh) / 0.24, 0.0, 1.0);
					// Sample slightly upward & toward sun for crisp 4-tone billowing cauliflower shading!
					float d_up = puff_fbm(vec2(mod(bank_az + sdir.x * 0.22 + per_x, per_x), bank_el + 0.26), per_x);
					float lit_val = clamp(0.42 + (density - d_up) * 1.85 + smoothstep(0.06, 0.24, q_y) * 0.48 - (1.0 - base_cut) * 0.35, 0.0, 1.0);
					float q_lit = floor(lit_val * 4.0) / 3.0;
					vec3 c_col = (q_lit < 0.30) ? cloud_shadow : ((q_lit < 0.68) ? cloud_mid : cloud_lit);
					float silver = pow(sun_dot, 4.0) * (1.0 - thickness * 0.65);
					c_col += mix(horizon_glow, sun_tint, 0.5) * silver * 0.42;
					float c_alpha = smoothstep(0.0, 0.055, thickness) * base_cut * top_env * 0.88;
					col = mix(col, c_col, c_alpha);
				}
			}
		}

		// 6. 3-Layer Seamless 360° Distant Parallax Mountain Peaks & Pine-Ridge Silhouettes!
		float h_far = ridge_far(q_az);
		float h_mid = ridge_mid(q_az);
		float h_near = ridge_near(q_az);
		if (q_y < h_far) {
			float peak_t = clamp((h_far - q_y) / max(0.001, h_far), 0.0, 1.0);
			// Crisp snow/mist highlight along high sunlit mountain crests
			vec3 f_col = mix(mix(mountain_far, cloud_lit, 0.26), mountain_far, smoothstep(0.0, 0.22, peak_t));
			f_col = mix(f_col, sky_horizon, 0.22 * smoothstep(0.25, 1.0, peak_t));
			col = f_col;
		}
		if (q_y < h_mid) {
			float mid_t = clamp((h_mid - q_y) / max(0.001, h_mid), 0.0, 1.0);
			vec3 m_col = mix(mountain_mid * 1.12, mountain_mid * 0.88, smoothstep(0.0, 0.65, mid_t));
			// Soft valley mist between mid & far mountain ranges
			m_col = mix(m_col, sky_horizon, 0.14 * smoothstep(0.35, 1.0, mid_t));
			col = m_col;
		}
		if (q_y < h_near) {
			float near_t = clamp((h_near - q_y) / max(0.001, h_near), 0.0, 1.0);
			col = mix(mountain_near * 1.08, mountain_near * 0.82, near_t);
		}
	} else {
		float gb = clamp((-q_y - 0.02) * 2.4 + dither, 0.0, 1.0);
		float s_gb = floor(gb * 8.0) / 8.0;
		col = mix(ground_horizon, ground_bottom, s_gb);
	}

	COLOR = col;
}
