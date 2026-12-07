"""
Reusable True 2D3D / HD-2D Pixel-PBR Asset & WAV Audio Library for Godot 4.4+ Forward+
======================================================================================
Provides:
  - 6-tone hue-shifted color ramps (`hex_rgb`, `make_6tone_ramp`)
  - `OrthoPixelBuffer`: Vectorized 3D analytic ray-primitive engine (`add_ellipsoid`,
    `add_tapered_capsule`, `add_bell_hair_shell`, `add_obb`) outputting synchronized 8-direction
    Albedo + True 3D Camera-Space Normal + Un-outlined HDR Emissive sheets + 3D crease AO!
  - `TURNAROUND_DIRS`: Canonical 8-direction yaw table (FRONT -> 3/4 -> SIDE -> BACK 3/4 -> BACK -> ...)
  - `height_to_normal`, `alpha_to_volume_normal`, `selective_outline_rgba`
  - `PaddedAtlasBuilder` & `WavSynth`
"""

from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# Canonical 8 Turnaround Directions matching HD-2D reference turnaround sheets:
TURNAROUND_DIRS: list[tuple[str, str, float]] = [
    ("front", "FRONT", 0.0),
    ("front_left", "3/4", -45.0),
    ("left", "SIDE", -90.0),
    ("back_left", "BACK 3/4", -135.0),
    ("back", "BACK", 180.0),
    ("back_right", "BACK 3/4", 135.0),
    ("right", "SIDE", 90.0),
    ("front_right", "3/4", 45.0),
]

# Canonical 3 Pitch Elevation Bands for 24-Row (8 Yaw x 3 Pitch) 2D3D Characters:
#   Band 0 (Rows 0..7)   : Standard Level / 3/4 (+8.5 deg)
#   Band 1 (Rows 8..15)  : High-Angle Looking Down / Goc Nghieng Tren (+28.0 deg)
#   Band 2 (Rows 16..23) : Low-Angle Looking Up / Goc Nghieng Duoi (-16.0 deg)
CHARACTER_PITCH_BANDS: list[tuple[str, str, float]] = [
    ("level", "CHUAN NGANG (+8.5)", 8.5),
    ("top_tilt", "NGHIENG TREN (+28)", 28.0),
    ("low_tilt", "NGHIENG DUOI (-16)", -16.0),
]


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def make_6tone_ramp(
    shadow_hex: str,
    dark_hex: str,
    mid_hex: str,
    lit_hex: str,
    spec1_hex: str,
    spec2_hex: str | None = None,
) -> list[tuple[int, int, int]]:
    return [
        hex_rgb(shadow_hex),
        hex_rgb(dark_hex),
        hex_rgb(mid_hex),
        hex_rgb(lit_hex),
        hex_rgb(spec1_hex),
        hex_rgb(spec2_hex or spec1_hex),
    ]


def rot_y(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]], dtype=np.float32)


def rot_x(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]], dtype=np.float32)


def rot_z(deg: float) -> np.ndarray:
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]], dtype=np.float32)


def height_to_normal(h_map: np.ndarray, strength: float = 2.6, wrap: bool = True) -> np.ndarray:
    """Convert [H, W] float heightmap (0..1) to OpenGL/Godot tangent-space RGB normal map."""
    if wrap:
        dx = (np.roll(h_map, -1, axis=1) - np.roll(h_map, 1, axis=1)) * 0.5 * strength
        dy = (np.roll(h_map, -1, axis=0) - np.roll(h_map, 1, axis=0)) * 0.5 * strength
    else:
        dx = np.zeros_like(h_map)
        dy = np.zeros_like(h_map)
        dx[:, 1:-1] = (h_map[:, 2:] - h_map[:, :-2]) * 0.5 * strength
        dy[1:-1, :] = (h_map[2:, :] - h_map[:-2, :]) * 0.5 * strength
    nx = -dx
    ny = -dy
    nz = np.ones_like(h_map, dtype=np.float32)
    ln = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-6
    rgb = np.zeros((*h_map.shape, 3), dtype=np.uint8)
    rgb[..., 0] = np.clip((nx / ln * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    rgb[..., 1] = np.clip((ny / ln * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    rgb[..., 2] = np.clip((nz / ln * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    return rgb


def selective_outline_rgba(
    albedo: np.ndarray,
    emissive: np.ndarray | None = None,
    ink: tuple[int, int, int] = (20, 13, 24),
    blend_inner: float = 0.25,
) -> np.ndarray:
    """Apply crisp 1px selective dark outline around opaque non-emissive pixels."""
    out = albedo.copy()
    h, w, _ = out.shape
    if h < 3 or w < 3:
        return out
    opaque = albedo[..., 3] > 200
    emi_mask = (emissive[..., 3] > 40) if emissive is not None else np.zeros((h, w), dtype=bool)
    non_emi = opaque & (~emi_mask)

    rgb_f = albedo[..., :3].astype(np.float32)
    sr = np.zeros((h - 2, w - 2), dtype=np.float32)
    sg = np.zeros((h - 2, w - 2), dtype=np.float32)
    sb = np.zeros((h - 2, w - 2), dtype=np.float32)
    cnt = np.zeros((h - 2, w - 2), dtype=np.int32)

    for dy, dx in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        ys = slice(1 + dy, h - 1 + dy)
        xs = slice(1 + dx, w - 1 + dx)
        m = non_emi[ys, xs]
        mf = m.astype(np.float32)
        sr += rgb_f[ys, xs, 0] * mf
        sg += rgb_f[ys, xs, 1] * mf
        sb += rgb_f[ys, xs, 2] * mf
        cnt += m.astype(np.int32)

    mask = (~opaque[1:-1, 1:-1]) & (cnt > 0)
    if np.any(mask):
        c_safe = np.maximum(cnt[mask], 1).astype(np.float32)
        inv_b = 1.0 - blend_inner
        r = (ink[0] * inv_b + (sr[mask] / c_safe) * blend_inner).astype(np.uint8)
        g = (ink[1] * inv_b + (sg[mask] / c_safe) * blend_inner).astype(np.uint8)
        b = (ink[2] * inv_b + (sb[mask] / c_safe) * blend_inner).astype(np.uint8)
        sub = out[1:-1, 1:-1]
        sub[mask, 0] = r
        sub[mask, 1] = g
        sub[mask, 2] = b
        sub[mask, 3] = 255
    return out


class OrthoPixelBuffer:
    """
    True 3D Analytic Ray-Primitive Orthographic Pixel Buffer (Godot 2D3D Pipeline).
    Character/mob local space:
      X: +X = character left (viewer's right on FRONT)
      Y: +Y = up from footline (`y = 0` at `foot_row_from_bottom` above image bottom)
      Z: +Z = character forward (toward camera on FRONT yaw = 0 deg)
    """

    def __init__(self, w: int, h: int, pitch_deg: float = 8.5, foot_row_from_bottom: float = 10.0):
        self.w = w
        self.h = h
        self.foot_row_from_bottom = foot_row_from_bottom
        self.cx_col = float(w // 2)

        self.z = np.full((h, w), -1e9, dtype=np.float32)
        self.mat = np.zeros((h, w), dtype=np.int32)
        self.part = np.zeros((h, w), dtype=np.int32)
        self.nrm = np.zeros((h, w, 3), dtype=np.float32)
        self.nrm[..., 2] = 1.0

        xs = np.arange(w, dtype=np.float32) - self.cx_col
        ys = (h - 1 - np.arange(h, dtype=np.float32)) - self.foot_row_from_bottom
        self.gx, self.gy = np.meshgrid(xs, ys)

        self.pitch_deg = pitch_deg
        self.char_to_cam = np.eye(3, dtype=np.float32)

    def set_camera_yaw(self, yaw_deg: float) -> None:
        self.char_to_cam = rot_x(self.pitch_deg) @ rot_y(yaw_deg)

    def set_camera_angles(self, yaw_deg: float, pitch_deg: float | None = None) -> None:
        if pitch_deg is not None:
            self.pitch_deg = pitch_deg
        self.char_to_cam = rot_x(self.pitch_deg) @ rot_y(yaw_deg)

    def to_cam(self, pt: tuple[float, float, float] | np.ndarray) -> np.ndarray:
        v = np.asarray(pt, dtype=np.float32)
        return self.char_to_cam @ v

    def _screen_bbox(self, min_x: float, max_x: float, min_y: float, max_y: float) -> tuple[int, int, int, int]:
        x0 = max(0, int(math.floor(min_x + self.cx_col)))
        x1 = min(self.w, int(math.ceil(max_x + self.cx_col)) + 1)
        y0 = max(0, int(math.floor(self.h - 1 - self.foot_row_from_bottom - max_y)))
        y1 = min(self.h, int(math.ceil(self.h - 1 - self.foot_row_from_bottom - min_y)) + 1)
        return x0, x1, y0, y1

    def add_ellipsoid(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
        clip_y_local: tuple[float, float] | None = None,
    ) -> None:
        c_cam = self.to_cam(center)
        R_total = self.char_to_cam if local_rot is None else (self.char_to_cam @ local_rot)
        max_r = max(radii) + 1.5
        x0, x1, y0, y1 = self._screen_bbox(
            float(c_cam[0] - max_r),
            float(c_cam[0] + max_r),
            float(c_cam[1] - max_r),
            float(c_cam[1] + max_r),
        )
        if x0 >= x1 or y0 >= y1:
            return

        dx = self.gx[y0:y1, x0:x1] - c_cam[0]
        dy = self.gy[y0:y1, x0:x1] - c_cam[1]

        inv_r = 1.0 / np.asarray(radii, dtype=np.float32)
        M = inv_r[:, None] * R_total.T
        v0x = M[0, 0] * dx + M[0, 1] * dy
        v0y = M[1, 0] * dx + M[1, 1] * dy
        v0z = M[2, 0] * dx + M[2, 1] * dy

        m2 = M[:, 2]
        A = float(np.dot(m2, m2))
        B = 2.0 * (m2[0] * v0x + m2[1] * v0y + m2[2] * v0z)
        C = v0x * v0x + v0y * v0y + v0z * v0z - 1.0

        disc = B * B - 4.0 * A * C
        hit = disc >= 0.0
        if not np.any(hit):
            return

        sqrt_d = np.sqrt(np.maximum(0.0, disc))
        dz = (-B + sqrt_d) / (2.0 * A)
        z_hit = c_cam[2] + dz

        if clip_y_local is not None:
            qy = R_total[0, 1] * dx + R_total[1, 1] * dy + R_total[2, 1] * dz
            hit = hit & (qy >= clip_y_local[0]) & (qy <= clip_y_local[1])

        cur_z = self.z[y0:y1, x0:x1]
        win = hit & (z_hit > cur_z)
        if not np.any(win):
            return

        qx_s = v0x + m2[0] * dz
        qy_s = v0y + m2[1] * dz
        qz_s = v0z + m2[2] * dz
        n_local_x = qx_s * inv_r[0]
        n_local_y = qy_s * inv_r[1]
        n_local_z = qz_s * inv_r[2]

        nx = R_total[0, 0] * n_local_x + R_total[0, 1] * n_local_y + R_total[0, 2] * n_local_z
        ny = R_total[1, 0] * n_local_x + R_total[1, 1] * n_local_y + R_total[1, 2] * n_local_z
        nz = R_total[2, 0] * n_local_x + R_total[2, 1] * n_local_y + R_total[2, 2] * n_local_z
        nlen = np.maximum(1e-6, np.sqrt(nx * nx + ny * ny + nz * nz))

        cur_z[win] = z_hit[win]
        self.mat[y0:y1, x0:x1][win] = mat_id
        self.part[y0:y1, x0:x1][win] = part_id
        n_sub = self.nrm[y0:y1, x0:x1]
        n_sub[..., 0][win] = (nx / nlen)[win]
        n_sub[..., 1][win] = (ny / nlen)[win]
        n_sub[..., 2][win] = (nz / nlen)[win]

    def add_tapered_capsule(
        self,
        p0: tuple[float, float, float],
        p1: tuple[float, float, float],
        r0: float,
        r1: float,
        mat_id: int,
        part_id: int,
        flat_caps: bool = False,
    ) -> None:
        a = self.to_cam(p0)
        b = self.to_cam(p1)
        seg = b - a
        seg_len = float(np.linalg.norm(seg))
        max_r = max(r0, r1) + 1.2

        x0, x1, y0, y1 = self._screen_bbox(
            float(min(a[0], b[0]) - max_r),
            float(max(a[0], b[0]) + max_r),
            float(min(a[1], b[1]) - max_r),
            float(max(a[1], b[1]) + max_r),
        )
        if x0 >= x1 or y0 >= y1:
            return

        px = self.gx[y0:y1, x0:x1]
        py = self.gy[y0:y1, x0:x1]

        steps = max(2, int(math.ceil(seg_len * 1.8)) + 1)
        ts = np.linspace(0.08 if flat_caps else 0.0, 0.92 if flat_caps else 1.0, steps, dtype=np.float32)
        cx = a[0] + seg[0] * ts[:, None, None]
        cy = a[1] + seg[1] * ts[:, None, None]
        cz = a[2] + seg[2] * ts[:, None, None]
        rs = (r0 + (r1 - r0) * ts)[:, None, None]

        dx = px[None, :, :] - cx
        dy = py[None, :, :] - cy
        d2 = dx * dx + dy * dy
        r2 = rs * rs

        valid = d2 <= r2
        if not np.any(valid):
            return

        dz = np.sqrt(np.maximum(0.0, r2 - d2))
        z_cand = np.where(valid, cz + dz, -1e9)

        best_k = np.argmax(z_cand, axis=0)
        z_hit = np.take_along_axis(z_cand, best_k[None, :, :], axis=0)[0]

        cur_z = self.z[y0:y1, x0:x1]
        win = z_hit > cur_z
        if not np.any(win):
            return

        best_dx = np.take_along_axis(dx, best_k[None, :, :], axis=0)[0]
        best_dy = np.take_along_axis(dy, best_k[None, :, :], axis=0)[0]
        best_dz = np.take_along_axis(dz, best_k[None, :, :], axis=0)[0]
        best_r = np.take_along_axis(rs, best_k[None, :, :], axis=0)[0]
        inv_len = 1.0 / np.maximum(1e-5, best_r)

        cur_z[win] = z_hit[win]
        self.mat[y0:y1, x0:x1][win] = mat_id
        self.part[y0:y1, x0:x1][win] = part_id
        n_sub = self.nrm[y0:y1, x0:x1]
        n_sub[..., 0][win] = (best_dx * inv_len)[win]
        n_sub[..., 1][win] = (best_dy * inv_len)[win]
        n_sub[..., 2][win] = (best_dz * inv_len)[win]

    def add_bell_hair_shell(
        self,
        head_ctr: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        bob_flare: float = 0.95,
        hem_drop: float = 3.85,
        face_arch_width: float = 3.55,
        face_arch_top: float = 3.15,
        side_lock_z: float = 1.95,
    ) -> None:
        """Smooth rounded C2 bell-bob hair dome with CSG inverted-V face arch (matching reference sheet!)."""
        hx, hy, hz = head_ctr
        c_cam = self.to_cam(head_ctr)
        x0, x1, y0, y1 = self._screen_bbox(
            float(c_cam[0] - 9.5),
            float(c_cam[0] + 9.5),
            float(c_cam[1] - 9.5),
            float(c_cam[1] + 11.5),
        )
        if x0 >= x1 or y0 >= y1:
            return

        px = self.gx[y0:y1, x0:x1]
        py = self.gy[y0:y1, x0:x1]

        steps = 28
        ts = np.linspace(0.0, 1.0, steps, dtype=np.float32)
        yc_l = (hy - hem_drop) + (hem_drop + 2.55) * ts
        zc_l = hz - (0.85 - 0.45 * ts)
        bell = 1.0 - ts
        # Broad smooth crown dome (zero pointy peak!) tapering gently down to shoulder bob
        rx_char = 6.25 + 0.95 * bob_flare * (bell**0.75)
        ry_s = 2.65 + 3.45 * (ts**0.82)
        rz_char = 5.45 + 0.55 * ts

        cx_axis_x = float(self.char_to_cam[0, 0])
        cx_axis_z = float(self.char_to_cam[0, 2])
        rx_s = np.sqrt((rx_char * cx_axis_x) ** 2 + (rz_char * cx_axis_z) ** 2)
        rz_s = (rx_char * rz_char) / np.maximum(1e-4, rx_s)

        pts_char = np.stack([np.full_like(ts, hx), yc_l, zc_l], axis=0)
        pts_cam = self.char_to_cam @ pts_char

        dx = px[None, :, :] - pts_cam[0][:, None, None]
        dy = py[None, :, :] - pts_cam[1][:, None, None]

        inv_rx2 = 1.0 / (rx_s[:, None, None] ** 2)
        inv_ry2 = 1.0 / (ry_s[:, None, None] ** 2)
        u2 = dx * dx * inv_rx2 + dy * dy * inv_ry2
        valid = u2 <= 1.0
        if not np.any(valid):
            return

        dz = rz_s[:, None, None] * np.sqrt(np.maximum(0.0, 1.0 - u2))
        z_cand = pts_cam[2][:, None, None] + dz

        R_inv = self.char_to_cam.T
        ql_x = R_inv[0, 0] * px[None, :, :] + R_inv[0, 1] * py[None, :, :] + R_inv[0, 2] * z_cand - hx
        ql_y = R_inv[1, 0] * px[None, :, :] + R_inv[1, 1] * py[None, :, :] + R_inv[1, 2] * z_cand - hy
        ql_z = R_inv[2, 0] * px[None, :, :] + R_inv[2, 1] * py[None, :, :] + R_inv[2, 2] * z_cand - hz

        max_lock_z = side_lock_z + np.clip((ql_y - 1.15) * 1.45, 0.0, 5.5)
        clip_front_air = (ql_y < face_arch_top) & (ql_z > max_lock_z) & (np.abs(ql_x) >= face_arch_width * 0.92)

        arch_u = np.clip((ql_y - 0.35) / max(0.5, face_arch_top - 0.35), 0.0, 1.2)
        w_open = np.where(ql_y <= 0.35, face_arch_width, face_arch_width * (1.0 - arch_u))
        in_face_window = (ql_z > side_lock_z) & (np.abs(ql_x) < w_open) & (ql_y < face_arch_top)
        valid = valid & (~in_face_window) & (~clip_front_air)
        if not np.any(valid):
            return

        z_masked = np.where(valid, z_cand, -1e9)
        best_k = np.argmax(z_masked, axis=0)
        z_hit = np.take_along_axis(z_masked, best_k[None, :, :], axis=0)[0]

        cur_z = self.z[y0:y1, x0:x1]
        win = z_hit > cur_z
        if not np.any(win):
            return

        focus_cam = self.to_cam((hx, hy + 1.1, hz - 0.6))
        nx = (px - focus_cam[0]) / 7.2
        ny = (py - focus_cam[1]) / 6.8
        nz = np.maximum(0.18, (z_hit - focus_cam[2]) / 6.4)
        nlen = np.maximum(1e-6, np.sqrt(nx * nx + ny * ny + nz * nz))

        cur_z[win] = z_hit[win]
        self.mat[y0:y1, x0:x1][win] = mat_id
        self.part[y0:y1, x0:x1][win] = part_id
        n_sub = self.nrm[y0:y1, x0:x1]
        n_sub[..., 0][win] = (nx / nlen)[win]
        n_sub[..., 1][win] = (ny / nlen)[win]
        n_sub[..., 2][win] = (nz / nlen)[win]

    def add_obb(
        self,
        center: tuple[float, float, float],
        half_extents: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
    ) -> None:
        c_cam = self.to_cam(center)
        R_total = self.char_to_cam if local_rot is None else (self.char_to_cam @ local_rot)
        hx, hy, hz = half_extents
        max_r = math.sqrt(hx * hx + hy * hy + hz * hz) + 1.0

        x0, x1, y0, y1 = self._screen_bbox(
            float(c_cam[0] - max_r),
            float(c_cam[0] + max_r),
            float(c_cam[1] - max_r),
            float(c_cam[1] + max_r),
        )
        if x0 >= x1 or y0 >= y1:
            return

        dx = self.gx[y0:y1, x0:x1] - c_cam[0]
        dy = self.gy[y0:y1, x0:x1] - c_cam[1]

        ox = R_total[0, 0] * dx + R_total[1, 0] * dy
        oy = R_total[0, 1] * dx + R_total[1, 1] * dy
        oz = R_total[0, 2] * dx + R_total[1, 2] * dy
        d_vec = R_total[2, :]

        t_min = np.full_like(dx, -1e9)
        t_max = np.full_like(dx, 1e9)
        n_best = np.zeros((y1 - y0, x1 - x0, 3), dtype=np.float32)

        valid = np.ones_like(dx, dtype=bool)
        for axis, o_ax, h_ax in ((0, ox, hx), (1, oy, hy), (2, oz, hz)):
            da = float(d_vec[axis])
            if abs(da) < 1e-6:
                valid &= np.abs(o_ax) <= h_ax
            else:
                t1 = (-h_ax - o_ax) / da
                t2 = (h_ax - o_ax) / da
                t_enter = np.minimum(t1, t2)
                t_exit = np.maximum(t1, t2)
                sign_exit = 1.0 if da > 0 else -1.0
                face_n_cam = R_total[:, axis] * sign_exit
                better_exit = t_exit < t_max
                n_best[..., 0] = np.where(better_exit, face_n_cam[0], n_best[..., 0])
                n_best[..., 1] = np.where(better_exit, face_n_cam[1], n_best[..., 1])
                n_best[..., 2] = np.where(better_exit, face_n_cam[2], n_best[..., 2])
                t_min = np.maximum(t_min, t_enter)
                t_max = np.minimum(t_max, t_exit)

        hit = valid & (t_max >= t_min)
        if not np.any(hit):
            return

        z_hit = c_cam[2] + t_max
        cur_z = self.z[y0:y1, x0:x1]
        win = hit & (z_hit > cur_z)
        if not np.any(win):
            return

        cur_z[win] = z_hit[win]
        self.mat[y0:y1, x0:x1][win] = mat_id
        self.part[y0:y1, x0:x1][win] = part_id
        self.nrm[y0:y1, x0:x1][win] = n_best[win]

    # ------------------------------------------------------------------
    # True 3D Flat-Faceted Low-Poly Triangle-Mesh Rasterizer & Builders!
    # ------------------------------------------------------------------
    _ICO_CACHE: dict[tuple[int, int, int], tuple[np.ndarray, np.ndarray]] = {}

    def add_mesh(
        self,
        verts: np.ndarray,
        tris: np.ndarray,
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
        center: tuple[float, float, float] | None = None,
        double_sided: bool = False,
    ) -> None:
        v_arr = np.asarray(verts, dtype=np.float32)
        t_arr = np.asarray(tris, dtype=np.int32)
        if len(v_arr) == 0 or len(t_arr) == 0:
            return
        if local_rot is not None:
            v_arr = v_arr @ local_rot.T
        if center is not None:
            v_arr = v_arr + np.asarray(center, dtype=np.float32)
        v_cam = v_arr @ self.char_to_cam.T

        v0 = v_cam[t_arr[:, 0]]
        v1 = v_cam[t_arr[:, 1]]
        v2 = v_cam[t_arr[:, 2]]
        n = np.cross(v1 - v0, v2 - v0)
        n_len = np.linalg.norm(n, axis=1)
        valid = n_len > 1e-5
        if not np.any(valid):
            return
        v0, v1, v2, n, n_len = v0[valid], v1[valid], v2[valid], n[valid], n_len[valid]
        n = n / n_len[:, None]

        if not double_sided:
            c_mesh = v_cam.mean(axis=0)
            tri_c = (v0 + v1 + v2) / 3.0
            flip = np.sum(n * (tri_c - c_mesh), axis=1) < 0.0
            if np.any(flip):
                tmp = v1[flip].copy()
                v1[flip] = v2[flip]
                v2[flip] = tmp
                n[flip] = -n[flip]
        else:
            flip = n[:, 2] < 0.0
            if np.any(flip):
                tmp = v1[flip].copy()
                v1[flip] = v2[flip]
                v2[flip] = tmp
                n[flip] = -n[flip]

        front = n[:, 2] > 0.02
        if not np.any(front):
            return
        v0, v1, v2, n = v0[front], v1[front], v2[front], n[front]

        # Ensure positive 2D signed area (CCW in camera XY) for all front-facing triangles in one vectorized pass
        denom = (v1[:, 0] - v0[:, 0]) * (v2[:, 1] - v0[:, 1]) - (v1[:, 1] - v0[:, 1]) * (v2[:, 0] - v0[:, 0])
        ok = np.abs(denom) > 1e-5
        if not np.any(ok):
            return
        v0, v1, v2, n, denom = v0[ok], v1[ok], v2[ok], n[ok], denom[ok]
        neg = denom < 0.0
        if np.any(neg):
            tmp = v1[neg].copy()
            v1[neg] = v2[neg]
            v2[neg] = tmp
            denom[neg] = -denom[neg]

        # Single mesh-level clipped bounding box + fully vectorized (M, H, W) barycentric rasterization!
        min_x = float(min(v0[:, 0].min(), v1[:, 0].min(), v2[:, 0].min()))
        max_x = float(max(v0[:, 0].max(), v1[:, 0].max(), v2[:, 0].max()))
        min_y = float(min(v0[:, 1].min(), v1[:, 1].min(), v2[:, 1].min()))
        max_y = float(max(v0[:, 1].max(), v1[:, 1].max(), v2[:, 1].max()))
        x0, x1, y0, y1 = self._screen_bbox(min_x, max_x, min_y, max_y)
        if x0 >= x1 or y0 >= y1:
            return

        px = self.gx[y0:y1, x0:x1][None, :, :]
        py = self.gy[y0:y1, x0:x1][None, :, :]
        inv_d = (1.0 / denom)[:, None, None]

        ax, ay, az = v0[:, 0:1, None], v0[:, 1:2, None], v0[:, 2:3, None]
        bx, by, bz = v1[:, 0:1, None], v1[:, 1:2, None], v1[:, 2:3, None]
        cx, cy, cz = v2[:, 0:1, None], v2[:, 1:2, None], v2[:, 2:3, None]

        w0 = ((bx - px) * (cy - py) - (by - py) * (cx - px)) * inv_d
        w1 = ((cx - px) * (ay - py) - (cy - py) * (ax - px)) * inv_d
        w2 = 1.0 - w0 - w1
        eps = -1e-4
        inside = (w0 >= eps) & (w1 >= eps) & (w2 >= eps)
        if not np.any(inside):
            return

        z_cand = np.where(inside, w0 * az + w1 * bz + w2 * cz, -1e9)
        best_k = np.argmax(z_cand, axis=0)
        z_hit = np.take_along_axis(z_cand, best_k[None, :, :], axis=0)[0]

        cur_z = self.z[y0:y1, x0:x1]
        win = z_hit > cur_z
        if not np.any(win):
            return
        cur_z[win] = z_hit[win]
        self.mat[y0:y1, x0:x1][win] = mat_id
        self.part[y0:y1, x0:x1][win] = part_id
        self.nrm[y0:y1, x0:x1][win] = n[best_k[win]]

    @classmethod
    def _get_ico_unit(cls, detail: int, jitter_q: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
        key = (detail, jitter_q, seed)
        if key in cls._ICO_CACHE:
            return cls._ICO_CACHE[key]
        t = (1.0 + math.sqrt(5.0)) * 0.5
        verts = [
            np.array([-1, t, 0], dtype=np.float32), np.array([1, t, 0], dtype=np.float32),
            np.array([-1, -t, 0], dtype=np.float32), np.array([1, -t, 0], dtype=np.float32),
            np.array([0, -1, t], dtype=np.float32), np.array([0, 1, t], dtype=np.float32),
            np.array([0, -1, -t], dtype=np.float32), np.array([0, 1, -t], dtype=np.float32),
            np.array([t, 0, -1], dtype=np.float32), np.array([t, 0, 1], dtype=np.float32),
            np.array([-t, 0, -1], dtype=np.float32), np.array([-t, 0, 1], dtype=np.float32),
        ]
        verts = [v / np.linalg.norm(v) for v in verts]
        tris = [
            (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
            (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
            (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
            (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
        ]
        for _ in range(max(0, min(detail, 2))):
            mid_map: dict[tuple[int, int], int] = {}
            new_tris: list[tuple[int, int, int]] = []

            def midpoint(i0: int, i1: int) -> int:
                k = (min(i0, i1), max(i0, i1))
                if k in mid_map:
                    return mid_map[k]
                mv = verts[i0] + verts[i1]
                mv = mv / np.linalg.norm(mv)
                idx = len(verts)
                verts.append(mv)
                mid_map[k] = idx
                return idx

            for a, b, c in tris:
                ab, bc, ca = midpoint(a, b), midpoint(b, c), midpoint(c, a)
                new_tris.extend([(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)])
            tris = new_tris

        v_arr = np.asarray(verts, dtype=np.float32)
        if jitter_q > 0:
            rng = np.random.default_rng(seed * 7919 + 17)
            jit = jitter_q / 100.0
            scales = 1.0 + rng.uniform(-jit, jit, size=(len(v_arr), 1)).astype(np.float32)
            v_arr = v_arr * scales
        t_arr = np.asarray(tris, dtype=np.int32)
        cls._ICO_CACHE[key] = (v_arr, t_arr)
        return v_arr, t_arr

    def add_faceted_icosphere(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        detail: int = 1,
        jitter: float = 0.10,
        seed: int = 1,
        local_rot: np.ndarray | None = None,
        clip_y_min: float | None = None,
    ) -> None:
        v_unit, t_arr = self._get_ico_unit(detail, int(round(jitter * 100.0)), seed)
        v_scaled = v_unit * np.asarray(radii, dtype=np.float32)
        if clip_y_min is not None:
            v_scaled = v_scaled.copy()
            v_scaled[:, 1] = np.maximum(v_scaled[:, 1], clip_y_min)
        self.add_mesh(v_scaled, t_arr, mat_id, part_id, local_rot=local_rot, center=center, double_sided=False)

    def add_faceted_prism(
        self,
        p0: tuple[float, float, float],
        p1: tuple[float, float, float],
        r0: float,
        r1: float,
        sides: int,
        mat_id: int,
        part_id: int,
        twist_deg: float = 0.0,
        phase_deg: float = 0.0,
        scale_xz: tuple[float, float] = (1.0, 1.0),
    ) -> None:
        a = np.asarray(p0, dtype=np.float32)
        b = np.asarray(p1, dtype=np.float32)
        axis = b - a
        ln = float(np.linalg.norm(axis))
        if ln < 1e-4:
            return
        u_dir = axis / ln
        ref = np.array([0.0, 0.0, 1.0], dtype=np.float32) if abs(float(u_dir[2])) < 0.85 else np.array([1.0, 0.0, 0.0], dtype=np.float32)
        right = np.cross(ref, u_dir)
        right /= np.linalg.norm(right)
        fwd = np.cross(u_dir, right)
        fwd /= np.linalg.norm(fwd)

        ph0 = math.radians(phase_deg)
        tw = math.radians(twist_deg)
        verts: list[np.ndarray] = [a, b]
        for i in range(sides):
            ang = ph0 + i * math.tau / sides
            ca, sa = math.cos(ang) * scale_xz[0], math.sin(ang) * scale_xz[1]
            verts.append(a + (right * ca + fwd * sa) * r0)
            ca2, sa2 = math.cos(ang + tw) * scale_xz[0], math.sin(ang + tw) * scale_xz[1]
            verts.append(b + (right * ca2 + fwd * sa2) * r1)

        tris: list[tuple[int, int, int]] = []
        for i in range(sides):
            j = (i + 1) % sides
            b0, t0 = 2 + i * 2, 3 + i * 2
            b1, t1 = 2 + j * 2, 3 + j * 2
            tris.append((b0, t0, t1))
            tris.append((b0, t1, b1))
            if r0 > 0.05:
                tris.append((0, b0, b1))
            if r1 > 0.05:
                tris.append((1, t1, t0))
        self.add_mesh(np.asarray(verts, dtype=np.float32), np.asarray(tris, dtype=np.int32), mat_id, part_id)

    def add_chiseled_blade(
        self,
        p_base: tuple[float, float, float],
        p_tip: tuple[float, float, float],
        half_w: float,
        half_t: float,
        mat_id: int,
        part_id: int,
        side_hint: tuple[float, float, float] = (1.0, 0.0, 0.0),
        mid_t: float = 0.68,
        flare_mid: float = 1.15,
    ) -> None:
        a = np.asarray(p_base, dtype=np.float32)
        b = np.asarray(p_tip, dtype=np.float32)
        axis = b - a
        ln = float(np.linalg.norm(axis))
        if ln < 1e-4:
            return
        u_dir = axis / ln
        sh = np.asarray(side_hint, dtype=np.float32)
        edge = sh - u_dir * float(np.dot(sh, u_dir))
        if float(np.linalg.norm(edge)) < 1e-4:
            edge = np.cross(u_dir, np.array([0.0, 1.0, 0.0], dtype=np.float32))
            if float(np.linalg.norm(edge)) < 1e-4:
                edge = np.cross(u_dir, np.array([0.0, 0.0, 1.0], dtype=np.float32))
        edge /= np.linalg.norm(edge)
        flat = np.cross(u_dir, edge)
        flat /= np.linalg.norm(flat)

        m = a + axis * mid_t
        w0, w1 = half_w, half_w * flare_mid
        t0, t1 = half_t, half_t * 0.92
        verts = np.asarray([
            a + edge * w0, a + flat * t0, a - edge * w0, a - flat * t0,  # 0..3 base diamond
            m + edge * w1, m + flat * t1, m - edge * w1, m - flat * t1,  # 4..7 mid diamond
            b, a,                                                        # 8 tip, 9 base center
        ], dtype=np.float32)
        tris = []
        for i in range(4):
            j = (i + 1) % 4
            tris.append((i, 4 + i, 4 + j))
            tris.append((i, 4 + j, j))
            tris.append((4 + i, 8, 4 + j))
            tris.append((9, i, j))
        self.add_mesh(verts, np.asarray(tris, dtype=np.int32), mat_id, part_id)

    def add_pleated_cape(
        self,
        top_pts: list[tuple[float, float, float]],
        bot_pts: list[tuple[float, float, float]],
        mat_id: int,
        part_id: int,
        mid_pts: list[tuple[float, float, float]] | None = None,
    ) -> None:
        """Connected multi-panel faceted pleated polygonal cloak/coat-tail (double-sided, zero tubes!)."""
        n_cols = min(len(top_pts), len(bot_pts))
        if n_cols < 2:
            return
        if mid_pts is None:
            mid_pts = [
                (
                    0.5 * (top_pts[i][0] + bot_pts[i][0]),
                    0.5 * (top_pts[i][1] + bot_pts[i][1]),
                    0.5 * (top_pts[i][2] + bot_pts[i][2]) - (0.7 if i % 2 == 1 else -0.4),
                )
                for i in range(n_cols)
            ]
        verts = np.asarray(list(top_pts[:n_cols]) + list(mid_pts[:n_cols]) + list(bot_pts[:n_cols]), dtype=np.float32)
        tris: list[tuple[int, int, int]] = []
        for i in range(n_cols - 1):
            t0, t1 = i, i + 1
            m0, m1 = n_cols + i, n_cols + i + 1
            b0, b1 = 2 * n_cols + i, 2 * n_cols + i + 1
            tris.extend([(t0, m0, m1), (t0, m1, t1), (m0, b0, b1), (m0, b1, m1)])
        self.add_mesh(verts, np.asarray(tris, dtype=np.int32), mat_id, part_id, double_sided=True)


def shade_ortho_buffer(
    buf: OrthoPixelBuffer,
    ramps: dict[int, list[tuple[int, int, int]]],
    emissive_mats: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    hair_mat_ids: set[int] | None = None,
    spec_mat_ids: set[int] | None = None,
    skin_mat_ids: set[int] | None = None,
    crown_y_min: float = 34.0,
    outline_ink: tuple[int, int, int] = (20, 13, 24),
    post_paint_fn=None,
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """
    Generic 2D3D pixel-shader pass for OrthoPixelBuffer:
      - 3D part-boundary & overhang crease AO
      - Consistent top-left key light quantized to 6-tone hue-shifted ramps
      - Selective HDR emissive masks (core + glow)
      - Optional `post_paint_fn(albedo, emissive, buf)` for eyes/runes before sel-out
      - 1px selective dark outline strictly around non-emissive pixels
      - Camera-space 3D Normal Map export (+X right, +Y up, +Z toward viewer)
    """
    h, w = buf.h, buf.w
    occ = buf.mat > 0
    emi_set = set(emissive_mats.keys()) if emissive_mats else set()
    hair_set = hair_mat_ids or set()
    spec_set = spec_mat_ids or set()
    skin_set = skin_mat_ids or set()

    is_emi_px = np.zeros((h, w), dtype=bool)
    for em_id in emi_set:
        is_emi_px |= (buf.mat == em_id)

    crease_ao = np.zeros((h, w), dtype=np.float32)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        z_nb = np.roll(np.roll(buf.z, dy, axis=0), dx, axis=1)
        p_nb = np.roll(np.roll(buf.part, dy, axis=0), dx, axis=1)
        m_nb = np.roll(np.roll(buf.mat, dy, axis=0), dx, axis=1)
        emi_nb = np.roll(np.roll(is_emi_px, dy, axis=0), dx, axis=1)
        valid_nb = (m_nb > 0) & (~emi_nb)
        overlapped = occ & valid_nb & (p_nb != buf.part) & ((z_nb - buf.z) > 0.75)
        crease_ao = np.where(overlapped, np.maximum(crease_ao, 0.34), crease_ao)

    z_up = np.roll(buf.z, 1, axis=0)
    p_up = np.roll(buf.part, 1, axis=0)
    m_up = np.roll(buf.mat, 1, axis=0)
    emi_up = np.roll(is_emi_px, 1, axis=0)
    under_hang = occ & (m_up > 0) & (~emi_up) & (p_up != buf.part) & ((z_up - buf.z) > 0.50)
    crease_ao = np.where(under_hang, np.maximum(crease_ao, 0.44), crease_ao)

    key_dir = np.array([-0.48, 0.58, 0.66], dtype=np.float32)
    key_dir /= np.linalg.norm(key_dir)
    half_dir = key_dir + np.array([0.0, 0.0, 1.0], dtype=np.float32)
    half_dir /= np.linalg.norm(half_dir)

    ndl = buf.nrm[..., 0] * key_dir[0] + buf.nrm[..., 1] * key_dir[1] + buf.nrm[..., 2] * key_dir[2]
    ndh = buf.nrm[..., 0] * half_dir[0] + buf.nrm[..., 1] * half_dir[1] + buf.nrm[..., 2] * half_dir[2]
    shade_val = np.clip(ndl * 0.62 + 0.45 - crease_ao, 0.0, 1.0)

    albedo = np.zeros((h, w, 4), dtype=np.uint8)
    emissive = np.zeros((h, w, 4), dtype=np.uint8)

    for mat_id, ramp in ramps.items():
        mask = buf.mat == mat_id
        if not np.any(mask):
            continue
        sv = shade_val[mask]
        band = np.zeros(sv.shape, dtype=np.int32)
        band = np.where(sv >= 0.27, 1, band)
        band = np.where(sv >= 0.50, 2, band)
        band = np.where(sv >= 0.73, 3, band)

        if mat_id in hair_set:
            crown_zone = (buf.gy[mask] > crown_y_min) & (crease_ao[mask] < 0.14)
            band = np.where(crown_zone & (ndh[mask] > 0.905), 4, band)
            band = np.where(crown_zone & (ndh[mask] > 0.955), 5, band)
        elif mat_id in spec_set:
            band = np.where(ndh[mask] > 0.87, 4, band)
        elif mat_id in skin_set:
            band = np.clip(band, 1, 3)

        ramp_arr = np.asarray(ramp, dtype=np.uint8)
        albedo[mask, :3] = ramp_arr[band]
        albedo[mask, 3] = 255

        if emissive_mats and mat_id in emissive_mats:
            core_rgb, glow_rgb = emissive_mats[mat_id]
            nz_w = buf.nrm[mask, 2]
            is_core = nz_w > 0.50
            core_c = np.asarray(core_rgb, dtype=np.uint8)
            glow_c = np.asarray(glow_rgb, dtype=np.uint8)
            col_e = np.where(is_core[:, None], core_c[None, :], glow_c[None, :])
            albedo[mask, :3] = col_e
            emissive[mask, :3] = col_e
            emissive[mask, 3] = 255

    if post_paint_fn is not None:
        post_paint_fn(albedo, emissive, buf)

    # Selective 1px dark outline strictly around non-emissive body pixels
    out_adds: list[tuple[int, int, tuple[int, int, int, int]]] = []
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if albedo[y, x, 3] == 0:
                sr = sg = sb = cnt = 0
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny, nx = y + dy, x + dx
                    if albedo[ny, nx, 3] > 200 and not is_emi_px[ny, nx] and emissive[ny, nx, 3] < 40:
                        sr += int(albedo[ny, nx, 0])
                        sg += int(albedo[ny, nx, 1])
                        sb += int(albedo[ny, nx, 2])
                        cnt += 1
                if cnt > 0:
                    r = int(outline_ink[0] * 0.75 + (sr / cnt) * 0.25)
                    g = int(outline_ink[1] * 0.75 + (sg / cnt) * 0.25)
                    b = int(outline_ink[2] * 0.75 + (sb / cnt) * 0.25)
                    out_adds.append((y, x, (r, g, b, 255)))

    for y, x, col in out_adds:
        albedo[y, x] = col
        buf.nrm[y, x] = (0.0, 0.0, 0.85)
        occ[y, x] = True

    nrm_rgba = np.zeros((h, w, 4), dtype=np.uint8)
    nrm_rgba[..., 0] = 128
    nrm_rgba[..., 1] = 128
    nrm_rgba[..., 2] = 255
    nrm_rgba[occ, 0] = np.clip((buf.nrm[occ, 0] * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm_rgba[occ, 1] = np.clip((buf.nrm[occ, 1] * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm_rgba[occ, 2] = np.clip((np.maximum(0.15, buf.nrm[occ, 2]) * 0.5 + 0.5) * 255.0, 0, 255).astype(np.uint8)
    nrm_rgba[occ, 3] = 255

    return (
        Image.fromarray(albedo, "RGBA"),
        Image.fromarray(nrm_rgba, "RGBA"),
        Image.fromarray(emissive, "RGBA"),
    )


def render_8dir_turnaround_board(
    alb_sheet: Image.Image,
    emi_sheet: Image.Image,
    nrm_sheet: Image.Image,
    frame_w: int,
    frame_h: int,
    scale: int = 5,
    extra_cols: list[tuple[str, int, int]] | None = None,
) -> Image.Image:
    """Composites a clean dark-slate 8-direction presentation turnaround board with bloom."""
    bg_col = (48, 47, 63, 255)
    pad_x = 24
    cell_w = int(frame_w * scale * 0.78)
    sprite_h = frame_h * scale
    has_bot = bool(extra_cols)
    board_w = pad_x * 2 + cell_w * 8
    board_h = 20 + sprite_h + 36 + (int(sprite_h * 0.76) + 34 if has_bot else 0)
    board = Image.new("RGBA", (board_w, board_h), bg_col)

    def paste_bloom(alb_c: Image.Image, emi_c: Image.Image | None, cx: int, dy: int, sc: int) -> None:
        up_a = alb_c.resize((alb_c.width * sc, alb_c.height * sc), Image.Resampling.NEAREST)
        dx = cx - up_a.width // 2
        if emi_c is not None:
            up_e = emi_c.resize((emi_c.width * sc, emi_c.height * sc), Image.Resampling.NEAREST)
            for rad, boost in ((sc * 2.2, 0.85), (sc * 0.9, 1.05)):
                g_img = up_e.filter(ImageFilter.GaussianBlur(radius=rad))
                ga = np.array(g_img, dtype=np.float32)
                if ga[..., 3].max() > 1:
                    x0 = max(0, dx)
                    y0 = max(0, dy)
                    x1 = min(board.width, dx + up_a.width)
                    y1 = min(board.height, dy + up_a.height)
                    sub = np.array(board.crop((x0, y0, x1, y1)), dtype=np.float32)
                    ga_sub = ga[y0 - dy : y1 - dy, x0 - dx : x1 - dx]
                    af = (ga_sub[..., 3:4] / 255.0) * boost
                    sub[..., :3] = np.clip(sub[..., :3] + ga_sub[..., :3] * af, 0, 255)
                    board.paste(Image.fromarray(sub.astype(np.uint8), "RGBA"), (x0, y0))
        board.alpha_composite(up_a, (dx, dy))

    draw = ImageDraw.Draw(board)
    for r_idx, (_k, lbl, _yaw) in enumerate(TURNAROUND_DIRS):
        box = (0, r_idx * frame_h, frame_w, (r_idx + 1) * frame_h)
        cx = pad_x + r_idx * cell_w + cell_w // 2
        paste_bloom(alb_sheet.crop(box), emi_sheet.crop(box), cx, 14, scale)
        draw.text((cx - len(lbl) * 3, 14 + sprite_h - 14), lbl, fill=(154, 150, 178, 255))

    if extra_cols:
        sc2 = max(2, int(scale * 0.68))
        step2 = int(frame_w * sc2 * 0.84)
        y2 = 14 + sprite_h + 24
        start_x = (board_w - len(extra_cols) * step2) // 2 + step2 // 2
        for i, (lbl, col_i, row_i) in enumerate(extra_cols):
            cx = start_x + i * step2
            box = (col_i * frame_w, row_i * frame_h, (col_i + 1) * frame_w, (row_i + 1) * frame_h)
            if lbl.endswith("NRM"):
                paste_bloom(nrm_sheet.crop(box), None, cx, y2, sc2)
            else:
                paste_bloom(alb_sheet.crop(box), emi_sheet.crop(box), cx, y2, sc2)
            draw.text((cx - len(lbl) * 3, y2 + frame_h * sc2 - 10), lbl, fill=(154, 150, 178, 255))

    return board


def render_multipitch_turnaround_board(
    alb_sheet: Image.Image,
    emi_sheet: Image.Image,
    nrm_sheet: Image.Image,
    frame_w: int,
    frame_h: int,
    scale: int = 3,
    title: str = "",
) -> Image.Image:
    """Render a 3-row multi-pitch comparison board: TOP TILT (+28), LEVEL (+8.5), LOW TILT (-16) across all 8 yaw views + FRONT NRM."""
    pad_x = 180
    top_h = 34 if title else 14
    cell_w = frame_w * scale + 12
    row_h = frame_h * scale + 28
    board_w = pad_x + cell_w * 9 + 24
    board_h = top_h + row_h * 3 + 16
    board = Image.new("RGBA", (board_w, board_h), (46, 45, 62, 255))
    draw = ImageDraw.Draw(board)
    if title:
        draw.text((22, 10), title, fill=(238, 232, 200, 255))

    # Visual order top-to-bottom: Top Tilt (Band 1), Level (Band 0), Low Tilt (Band 2)
    band_order = (
        (1, "NGHIENG TREN (+28)"),
        (0, "CHUAN NGANG (+8.5)"),
        (2, "NGHIENG DUOI (-16)"),
    )
    for bi, (p_idx, band_lbl) in enumerate(band_order):
        ry = top_h + bi * row_h
        draw.text((16, ry + frame_h * scale // 2 - 6), band_lbl, fill=(198, 210, 235, 255))
        for r_idx, (_k, lbl, _yaw) in enumerate(TURNAROUND_DIRS):
            row_sheet = p_idx * 8 + r_idx
            box = (0, row_sheet * frame_h, frame_w, (row_sheet + 1) * frame_h)
            cell = alb_sheet.crop(box).resize((frame_w * scale, frame_h * scale), Image.Resampling.NEAREST)
            dx = pad_x + r_idx * cell_w
            board.alpha_composite(cell, (dx, ry))
            if bi == 0:
                draw.text((dx + (frame_w * scale) // 2 - len(lbl) * 3, ry - 12), lbl, fill=(166, 164, 192, 255))
        # Extra 9th column: FRONT 3D Normal Map for this pitch band!
        nbox = (0, (p_idx * 8) * frame_h, frame_w, (p_idx * 8 + 1) * frame_h)
        ncell = nrm_sheet.crop(nbox).resize((frame_w * scale, frame_h * scale), Image.Resampling.NEAREST)
        dx_n = pad_x + 8 * cell_w
        board.alpha_composite(ncell, (dx_n, ry))
        if bi == 0:
            draw.text((dx_n + (frame_w * scale) // 2 - 24, ry - 12), "FRONT NRM", fill=(166, 164, 192, 255))
    return board


class WavSynth:
    """Procedural 44.1 kHz 16-bit mono PCM WAV synthesizer for crisp pixel-game SFX & BGM."""

    SAMPLE_RATE = 44100

    @classmethod
    def new_buffer(cls, dur_s: float) -> np.ndarray:
        return np.zeros(max(1, int(math.ceil(dur_s * cls.SAMPLE_RATE))), dtype=np.float32)

    @classmethod
    def mix_tone(
        cls,
        buf: np.ndarray,
        start_s: float,
        dur_s: float,
        f0: float,
        f1: float,
        wave_type: str = "square",
        gain: float = 0.2,
        decay: float = 1.35,
    ) -> None:
        i0 = max(0, int(start_s * cls.SAMPLE_RATE))
        n = min(int(dur_s * cls.SAMPLE_RATE), len(buf) - i0)
        if i0 >= len(buf) or n <= 0:
            return
        prog = np.linspace(0.0, 1.0, n, dtype=np.float32)
        freq = f0 + (f1 - f0) * prog
        phase = np.cumsum(freq / cls.SAMPLE_RATE) % 1.0
        if wave_type == "square":
            sig = np.where(phase < 0.5, 1.0, -1.0)
        elif wave_type == "sawtooth":
            sig = 2.0 * phase - 1.0
        elif wave_type == "triangle":
            sig = 1.0 - 4.0 * np.abs(np.round(phase - 0.25) - (phase - 0.25))
        else:
            sig = np.sin(phase * math.pi * 2.0)
        attack = np.minimum(1.0, np.arange(n, dtype=np.float32) / 90.0)
        env = attack * ((1.0 - prog) ** decay)
        buf[i0 : i0 + n] += (sig * gain * env).astype(np.float32)

    @classmethod
    def mix_noise(
        cls,
        buf: np.ndarray,
        start_s: float,
        dur_s: float,
        gain: float = 0.2,
        smooth_k: int = 10,
        seed: int = 1337,
    ) -> None:
        i0 = max(0, int(start_s * cls.SAMPLE_RATE))
        n = min(int(dur_s * cls.SAMPLE_RATE), len(buf) - i0)
        if i0 >= len(buf) or n <= 0:
            return
        rng = np.random.default_rng(seed)
        raw = rng.uniform(-1.0, 1.0, n).astype(np.float32)
        if smooth_k > 1:
            kernel = np.ones(smooth_k, dtype=np.float32) / float(smooth_k)
            raw = np.convolve(raw, kernel, mode="same")
        env = (1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32)) ** 1.4
        buf[i0 : i0 + n] += raw * gain * env

    @classmethod
    def save_wav(cls, buf: np.ndarray, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        peak = float(np.max(np.abs(buf))) if len(buf) > 0 else 1.0
        if peak > 0.92:
            buf = buf * (0.92 / peak)
        pcm = np.clip(buf * 32767.0, -32768, 32767).astype("<i2")
        with wave.open(str(out_path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(cls.SAMPLE_RATE)
            wf.writeframes(pcm.tobytes())
