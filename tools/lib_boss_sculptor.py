"""
True Sculptural 2D3D / HD-2D Boss Modeling & 3D-Space Surface Relief Engine.

Replaces flat-faceted low-poly primitives (hexagonal prisms, OBB boxes, diamond wing kites)
with smooth Phong-interpolated lofted organic shells, Catmull-Rom anatomical splines,
billowing tattered cloth/sails, multi-feather / bat-membrane / stained-butterfly / webbed-fin
wings, and rotation-invariant 3D object-space procedural pixel relief (dragon scales, gnarled
bark, Voronoi magma basalt, clinker wood planks, fluted gothic armor, harlequin & Nemes cloth,
translucent gel caustics, and feather barbs).

100% vectorized NumPy over tight bounding boxes so all 5,664 boss frames bake rapidly across
Windows multiprocessing workers.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPTS = ROOT / ".agents" / "skills" / "godot-3d2d-assets" / "scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from lib_pixel_pbr import OrthoPixelBuffer, rot_x, rot_y, rot_z

# 3D Object-Space Material Surface Relief Modes
RELIEF_NONE = 0
RELIEF_SCALES = 1          # Imbricated staggered dragon / sea-serpent scales
RELIEF_BARK = 2            # Gnarled longitudinal wood-bark fissures & knots
RELIEF_VORONOI_BASALT = 3  # Craggy cellular volcanic basalt + glowing magma cracks
RELIEF_CHITIN = 4          # Segmented sleek insectoid carapace tergites
RELIEF_FLUTED_ARMOR = 5    # Fluted gothic plate ridges & raised filigree grooves
RELIEF_WOOD_PLANKS = 6     # Clinker ship hull wooden planking strakes & rivets
RELIEF_HARLEQUIN = 7       # 3D-locked harlequin diamond check pattern
RELIEF_NEMES_STRIPES = 8   # Pharaoh striped Nemes headdress cloth folds
RELIEF_GEL_CAUSTIC = 9     # Glossy translucent royal gel caustics & bubbles
RELIEF_FEATHER_BARBS = 10  # Angled feather vane barbules along rachis
RELIEF_BONE_VEIN = 11      # Organic striations / sclera veins / skeletal grain
RELIEF_BROCADE = 12        # Embroidered ecclesiastical / royal cloth trim


def _normalize(v: np.ndarray, eps: float = 1e-6) -> np.ndarray:
    n = np.linalg.norm(v, axis=-1, keepdims=True)
    return v / np.maximum(eps, n)


def _cross3_batch(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Fast 3D cross product for (N, 3) arrays without np.cross moveaxis overhead."""
    out = np.empty_like(a)
    out[:, 0] = a[:, 1] * b[:, 2] - a[:, 2] * b[:, 1]
    out[:, 1] = a[:, 2] * b[:, 0] - a[:, 0] * b[:, 2]
    out[:, 2] = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
    return out


def _cross3_vec(a: tuple[float, float, float] | np.ndarray, b: tuple[float, float, float] | np.ndarray) -> tuple[float, float, float]:
    return (
        float(a[1] * b[2] - a[2] * b[1]),
        float(a[2] * b[0] - a[0] * b[2]),
        float(a[0] * b[1] - a[1] * b[0]),
    )


def eval_catmull_rom(
    pts: list[tuple[float, float, float]] | np.ndarray,
    n_samples: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Evaluate a smooth Catmull-Rom spline through 3D control points.
    Returns (P, T, N, B, arc_len) each of shape (n_samples, 3) (arc_len is (n_samples,)),
    using twist-free parallel transport frames (T, N, B). Zero np.cross overhead!
    """
    ctrl = np.asarray(pts, dtype=np.float32)
    m = len(ctrl)
    if m < 2:
        raise ValueError("eval_catmull_rom requires at least 2 points")
    if m == 2:
        ts = np.linspace(0.0, 1.0, n_samples, dtype=np.float32)[:, None]
        P = ctrl[0:1] * (1.0 - ts) + ctrl[1:2] * ts
    else:
        ext = np.vstack([2.0 * ctrl[0] - ctrl[1], ctrl, 2.0 * ctrl[-1] - ctrl[-2]])
        segs = m - 1
        u_all = np.linspace(0.0, float(segs), n_samples, dtype=np.float32)
        seg_i = np.minimum(segs - 1, np.floor(u_all).astype(np.int32))
        t = (u_all - seg_i)[:, None]
        p0 = ext[seg_i]
        p1 = ext[seg_i + 1]
        p2 = ext[seg_i + 2]
        p3 = ext[seg_i + 3]
        t2 = t * t
        t3 = t2 * t
        P = 0.5 * (
            (2.0 * p1)
            + (-p0 + p2) * t
            + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
            + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
        )

    T = np.zeros_like(P)
    T[1:-1] = P[2:] - P[:-2]
    T[0] = P[1] - P[0]
    T[-1] = P[-1] - P[-2]
    tlen = np.sqrt(T[:, 0] ** 2 + T[:, 1] ** 2 + T[:, 2] ** 2)
    T = T / np.maximum(1e-6, tlen)[:, None]

    dp = np.diff(P, axis=0)
    ds = np.sqrt(dp[:, 0] ** 2 + dp[:, 1] ** 2 + dp[:, 2] ** 2)
    arc = np.concatenate([[0.0], np.cumsum(ds)]).astype(np.float32)

    N = np.zeros_like(P)
    B = np.zeros_like(P)
    tx0, ty0, tz0 = float(T[0, 0]), float(T[0, 1]), float(T[0, 2])
    rx, ry, rz = (1.0, 0.0, 0.0) if abs(tz0) > 0.90 else (0.0, 0.0, 1.0)
    dot0 = rx * tx0 + ry * ty0 + rz * tz0
    nx, ny, nz = rx - dot0 * tx0, ry - dot0 * ty0, rz - dot0 * tz0
    nl = max(1e-6, math.sqrt(nx * nx + ny * ny + nz * nz))
    nx, ny, nz = nx / nl, ny / nl, nz / nl
    N[0] = (nx, ny, nz)
    B[0] = (ty0 * nz - tz0 * ny, tz0 * nx - tx0 * nz, tx0 * ny - ty0 * nx)

    t_list = T.tolist()
    for i in range(1, n_samples):
        ptx, pty, ptz = t_list[i - 1]
        ctx, cty, ctz = t_list[i]
        vx = pty * ctz - ptz * cty
        vy = ptz * ctx - ptx * ctz
        vz = ptx * cty - pty * ctx
        s_len = math.sqrt(vx * vx + vy * vy + vz * vz)
        if s_len >= 1e-5:
            ax, ay, az = vx / s_len, vy / s_len, vz / s_len
            c_ang = max(-1.0, min(1.0, ptx * ctx + pty * cty + ptz * ctz))
            ang = math.acos(c_ang)
            ca, sa = math.cos(ang), math.sin(ang)
            omc = 1.0 - ca
            adn = ax * nx + ay * ny + az * nz
            cx_n = ay * nz - az * ny
            cy_n = az * nx - ax * nz
            cz_n = ax * ny - ay * nx
            nx, ny, nz = (
                nx * ca + cx_n * sa + ax * adn * omc,
                ny * ca + cy_n * sa + ay * adn * omc,
                nz * ca + cz_n * sa + az * adn * omc,
            )
        dt = nx * ctx + ny * cty + nz * ctz
        nx, ny, nz = nx - dt * ctx, ny - dt * cty, nz - dt * ctz
        nl = max(1e-6, math.sqrt(nx * nx + ny * ny + nz * nz))
        nx, ny, nz = nx / nl, ny / nl, nz / nl
        N[i] = (nx, ny, nz)
        B[i] = (cty * nz - ctz * ny, ctz * nx - ctx * nz, ctx * ny - cty * nx)

    return P, T, N, B, arc


def _compute_smooth_vertex_normals(verts: np.ndarray, tris: np.ndarray) -> np.ndarray:
    """Area-weighted smooth per-vertex normals for a triangle mesh."""
    v0 = verts[tris[:, 0]]
    v1 = verts[tris[:, 1]]
    v2 = verts[tris[:, 2]]
    fn = _cross3_batch(v1 - v0, v2 - v0)
    vn = np.zeros_like(verts, dtype=np.float32)
    np.add.at(vn, tris[:, 0], fn)
    np.add.at(vn, tris[:, 1], fn)
    np.add.at(vn, tris[:, 2], fn)
    return _normalize(vn)


class SculptBuffer(OrthoPixelBuffer):
    """
    Extended 3D-to-Pixel sculptural buffer carrying:
      - Smooth Phong-interpolated triangle rasterization (add_smooth_mesh)
      - Per-pixel object-local rest-space UVW coordinates (self.uvw)
      - Per-pixel material surface relief tag (self.relief)
      - Organic spline, lofted shell, cloth/sail, gear, crown, weapon & 5 wing builders
    """

    def __init__(self, w: int, h: int, pitch_deg: float = 8.5, foot_row_from_bottom: float = 15.0) -> None:
        super().__init__(w, h, pitch_deg=pitch_deg, foot_row_from_bottom=foot_row_from_bottom)
        self.uvw = np.zeros((h, w, 3), dtype=np.float32)
        self.relief = np.zeros((h, w), dtype=np.int32)

    def sculpt_ellipsoid(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
        clip_y_local: tuple[float, float] | None = None,
        relief: int = RELIEF_NONE,
        uvw_scale: float = 1.0,
        uvw_offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
    ) -> None:
        """Smooth analytic ellipsoid with object-local UVW and surface relief support."""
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
        self.relief[y0:y1, x0:x1][win] = relief
        n_sub = self.nrm[y0:y1, x0:x1]
        n_sub[..., 0][win] = (nx / nlen)[win]
        n_sub[..., 1][win] = (ny / nlen)[win]
        n_sub[..., 2][win] = (nz / nlen)[win]

        u_sub = self.uvw[y0:y1, x0:x1]
        u_sub[..., 0][win] = (qx_s * radii[0] * uvw_scale + uvw_offset[0])[win]
        u_sub[..., 1][win] = (qy_s * radii[1] * uvw_scale + uvw_offset[1])[win]
        u_sub[..., 2][win] = (qz_s * radii[2] * uvw_scale + uvw_offset[2])[win]

    def sculpt_capsule(
        self,
        p0: tuple[float, float, float],
        p1: tuple[float, float, float],
        r0: float,
        r1: float,
        mat_id: int,
        part_id: int,
        flat_caps: bool = False,
        relief: int = RELIEF_NONE,
        uvw_offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
    ) -> None:
        """Smooth analytic tapered capsule with local UVW & relief tagging."""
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
        self.relief[y0:y1, x0:x1][win] = relief
        n_sub = self.nrm[y0:y1, x0:x1]
        n_sub[..., 0][win] = (best_dx * inv_len)[win]
        n_sub[..., 1][win] = (best_dy * inv_len)[win]
        n_sub[..., 2][win] = (best_dz * inv_len)[win]

        if relief != RELIEF_NONE:
            # Recover exact character-local position for rotation-invariant relief!
            p_cam_x = px[win]
            p_cam_y = py[win]
            p_cam_z = z_hit[win]
            Rt = self.char_to_cam.T
            lx = Rt[0, 0] * p_cam_x + Rt[0, 1] * p_cam_y + Rt[0, 2] * p_cam_z + uvw_offset[0]
            ly = Rt[1, 0] * p_cam_x + Rt[1, 1] * p_cam_y + Rt[1, 2] * p_cam_z + uvw_offset[1]
            lz = Rt[2, 0] * p_cam_x + Rt[2, 1] * p_cam_y + Rt[2, 2] * p_cam_z + uvw_offset[2]
            u_sub = self.uvw[y0:y1, x0:x1]
            u_sub[..., 0][win] = lx
            u_sub[..., 1][win] = ly
            u_sub[..., 2][win] = lz

    def add_smooth_mesh(
        self,
        verts: np.ndarray,
        tris: np.ndarray,
        v_normals: np.ndarray | None,
        mat_id: int,
        part_id: int,
        relief: int = RELIEF_NONE,
        v_uvw: np.ndarray | None = None,
        double_sided: bool = False,
    ) -> None:
        """
        Chunked vectorized Phong smooth-normal barycentric triangle rasterizer.
        Interpolates smooth per-vertex normals and rest-space UVW per winning pixel!
        """
        if len(tris) == 0:
            return
        v_arr = np.asarray(verts, dtype=np.float32)
        t_arr = np.asarray(tris, dtype=np.int32)
        if v_normals is None:
            vn_arr = _compute_smooth_vertex_normals(v_arr, t_arr)
        else:
            vn_arr = np.asarray(v_normals, dtype=np.float32)

        uvw_arr = v_arr if v_uvw is None else np.asarray(v_uvw, dtype=np.float32)

        v_cam = v_arr @ self.char_to_cam.T
        n_cam = vn_arr @ self.char_to_cam.T

        i0, i1, i2 = t_arr[:, 0], t_arr[:, 1], t_arr[:, 2]
        v0, v1, v2 = v_cam[i0], v_cam[i1], v_cam[i2]
        n0, n1, n2 = n_cam[i0], n_cam[i1], n_cam[i2]
        u0, u1, u2 = uvw_arr[i0], uvw_arr[i1], uvw_arr[i2]

        fn = _cross3_batch(v1 - v0, v2 - v0)
        fn_len = np.sqrt(fn[:, 0] ** 2 + fn[:, 1] ** 2 + fn[:, 2] ** 2)
        valid = fn_len > 1e-5
        if not np.any(valid):
            return
        v0, v1, v2 = v0[valid], v1[valid], v2[valid]
        n0, n1, n2 = n0[valid], n1[valid], n2[valid]
        u0, u1, u2 = u0[valid], u1[valid], u2[valid]
        fn = fn[valid] / fn_len[valid, None]

        if double_sided:
            flip = fn[:, 2] < 0.0
            if np.any(flip):
                v1_f, v2_f = v1[flip].copy(), v2[flip].copy()
                v1[flip], v2[flip] = v2_f, v1_f
                n0[flip] = -n0[flip]
                n1_f, n2_f = -n1[flip].copy(), -n2[flip].copy()
                n1[flip], n2[flip] = n2_f, n1_f
                u1_f, u2_f = u1[flip].copy(), u2[flip].copy()
                u1[flip], u2[flip] = u2_f, u1_f
                fn[flip] = -fn[flip]
            front = fn[:, 2] > 0.015
        else:
            front = fn[:, 2] > 0.015

        if not np.any(front):
            return
        v0, v1, v2 = v0[front], v1[front], v2[front]
        n0, n1, n2 = n0[front], n1[front], n2[front]
        u0, u1, u2 = u0[front], u1[front], u2[front]

        denom = (v1[:, 0] - v0[:, 0]) * (v2[:, 1] - v0[:, 1]) - (v1[:, 1] - v0[:, 1]) * (v2[:, 0] - v0[:, 0])
        ok = np.abs(denom) > 1e-5
        if not np.any(ok):
            return
        v0, v1, v2 = v0[ok], v1[ok], v2[ok]
        n0, n1, n2 = n0[ok], n1[ok], n2[ok]
        u0, u1, u2 = u0[ok], u1[ok], u2[ok]
        denom = denom[ok]

        neg = denom < 0.0
        if np.any(neg):
            v1_n, v2_n = v1[neg].copy(), v2[neg].copy()
            v1[neg], v2[neg] = v2_n, v1_n
            n1_n, n2_n = n1[neg].copy(), n2[neg].copy()
            n1[neg], n2[neg] = n2_n, n1_n
            u1_n, u2_n = u1[neg].copy(), u2[neg].copy()
            u1[neg], u2[neg] = u2_n, u1_n
            denom[neg] = -denom[neg]

        n_tris = len(v0)
        BATCH = 48
        for s0 in range(0, n_tris, BATCH):
            s1 = min(n_tris, s0 + BATCH)
            bv0, bv1, bv2 = v0[s0:s1], v1[s0:s1], v2[s0:s1]
            min_x = float(min(bv0[:, 0].min(), bv1[:, 0].min(), bv2[:, 0].min()))
            max_x = float(max(bv0[:, 0].max(), bv1[:, 0].max(), bv2[:, 0].max()))
            min_y = float(min(bv0[:, 1].min(), bv1[:, 1].min(), bv2[:, 1].min()))
            max_y = float(max(bv0[:, 1].max(), bv1[:, 1].max(), bv2[:, 1].max()))
            x0, x1, y0, y1 = self._screen_bbox(min_x, max_x, min_y, max_y)
            if x0 >= x1 or y0 >= y1:
                continue

            px = self.gx[y0:y1, x0:x1][None, :, :]
            py = self.gy[y0:y1, x0:x1][None, :, :]
            inv_d = (1.0 / denom[s0:s1])[:, None, None]

            ax, ay, az = bv0[:, 0:1, None], bv0[:, 1:2, None], bv0[:, 2:3, None]
            bx, by, bz = bv1[:, 0:1, None], bv1[:, 1:2, None], bv1[:, 2:3, None]
            cx, cy, cz = bv2[:, 0:1, None], bv2[:, 1:2, None], bv2[:, 2:3, None]

            w0 = ((bx - px) * (cy - py) - (by - py) * (cx - px)) * inv_d
            w1 = ((cx - px) * (ay - py) - (cy - py) * (ax - px)) * inv_d
            w2 = 1.0 - w0 - w1
            inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
            if not np.any(inside):
                continue

            z_cand = np.where(inside, w0 * az + w1 * bz + w2 * cz, -1e9)
            best_k = np.argmax(z_cand, axis=0)
            z_hit = np.take_along_axis(z_cand, best_k[None, :, :], axis=0)[0]

            cur_z = self.z[y0:y1, x0:x1]
            win = z_hit > cur_z
            if not np.any(win):
                continue

            wy, wx = np.nonzero(win)
            wk = best_k[wy, wx]
            gw0 = w0[wk, wy, wx][:, None]
            gw1 = w1[wk, wy, wx][:, None]
            gw2 = (1.0 - gw0 - gw1)

            idx = s0 + wk
            n_interp = gw0 * n0[idx] + gw1 * n1[idx] + gw2 * n2[idx]
            n_interp = _normalize(n_interp)
            # Ensure camera-facing smooth normal doesn't dip negative near grazing silhouettes
            n_interp[:, 2] = np.maximum(0.08, n_interp[:, 2])
            n_interp = _normalize(n_interp)

            u_interp = gw0 * u0[idx] + gw1 * u1[idx] + gw2 * u2[idx]

            cur_z[wy, wx] = z_hit[wy, wx]
            self.mat[y0:y1, x0:x1][wy, wx] = mat_id
            self.part[y0:y1, x0:x1][wy, wx] = part_id
            self.relief[y0:y1, x0:x1][wy, wx] = relief
            self.nrm[y0:y1, x0:x1][wy, wx] = n_interp
            self.uvw[y0:y1, x0:x1][wy, wx] = u_interp

    # ------------------------------------------------------------------
    # ORGANIC LOFTED SPLINE TUBES & ANATOMICAL SHELLS
    # ------------------------------------------------------------------

    def add_spline_tube(
        self,
        pts: list[tuple[float, float, float]] | np.ndarray,
        rx_profile: float | list[float] | Callable[[float], float],
        rz_profile: float | list[float] | Callable[[float], float] | None = None,
        mat_id: int = 1,
        part_id: int = 1,
        relief: int = RELIEF_NONE,
        n_rings: int = 18,
        n_sides: int = 14,
        ridge_amp: float = 0.0,
        ridge_freq: int = 0,
        twist: float = 0.0,
        cap_start: bool = True,
        cap_end: bool = True,
    ) -> None:
        """
        Smooth Phong-shaded lofted tube along any 3D Catmull-Rom curve.
        Zero hexagonal cylinder facets! Writes arc-length (s, theta*r, t) into UVW.
        """
        P, T, N, B, arc = eval_catmull_rom(pts, n_rings)
        ts = np.linspace(0.0, 1.0, n_rings, dtype=np.float32)

        def _eval_r(prof, t_arr):
            if callable(prof):
                return np.asarray([max(0.08, float(prof(float(t)))) for t in t_arr], dtype=np.float32)
            if isinstance(prof, (int, float)):
                return np.full(len(t_arr), max(0.08, float(prof)), dtype=np.float32)
            p_arr = np.asarray(prof, dtype=np.float32)
            return np.maximum(0.08, np.interp(t_arr, np.linspace(0.0, 1.0, len(p_arr)), p_arr)).astype(np.float32)

        rxs = _eval_r(rx_profile, ts)
        rzs = rxs if rz_profile is None else _eval_r(rz_profile, ts)
        avg_r = float(np.mean(0.5 * (rxs + rzs)))

        thetas = np.linspace(0.0, math.tau, n_sides, endpoint=False, dtype=np.float32)
        verts = np.zeros((n_rings * n_sides + 2, 3), dtype=np.float32)
        v_nrms = np.zeros_like(verts)
        v_uvw = np.zeros_like(verts)

        for i in range(n_rings):
            ang = thetas + twist * float(ts[i])
            flute = 1.0 + ridge_amp * np.cos(thetas * float(ridge_freq)) if ridge_freq > 0 and ridge_amp != 0.0 else 1.0
            ca = np.cos(ang) * rxs[i] * flute
            sa = np.sin(ang) * rzs[i] * flute
            ring_p = P[i][None, :] + ca[:, None] * N[i][None, :] + sa[:, None] * B[i][None, :]
            # Outward smooth normal of ellipse cross-section
            rn = (np.cos(ang) / max(0.1, float(rxs[i])))[:, None] * N[i][None, :] + (
                np.sin(ang) / max(0.1, float(rzs[i]))
            )[:, None] * B[i][None, :]
            i0 = i * n_sides
            verts[i0 : i0 + n_sides] = ring_p
            v_nrms[i0 : i0 + n_sides] = _normalize(rn)
            v_uvw[i0 : i0 + n_sides, 0] = arc[i]
            v_uvw[i0 : i0 + n_sides, 1] = thetas * avg_r
            v_uvw[i0 : i0 + n_sides, 2] = ts[i] * 12.0

        # End cap centers
        idx_s = n_rings * n_sides
        idx_e = idx_s + 1
        verts[idx_s] = P[0] - T[0] * (rxs[0] * 0.25 if cap_start else 0.0)
        v_nrms[idx_s] = -T[0]
        v_uvw[idx_s] = (0.0, 0.0, 0.0)
        verts[idx_e] = P[-1] + T[-1] * (rxs[-1] * 0.25 if cap_end else 0.0)
        v_nrms[idx_e] = T[-1]
        v_uvw[idx_e] = (arc[-1], 0.0, 12.0)

        # Build triangles with guaranteed outward CCW winding (since N x B = T!)
        tris: list[tuple[int, int, int]] = []
        for i in range(n_rings - 1):
            r0 = i * n_sides
            r1 = (i + 1) * n_sides
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                a, b, c, d = r0 + j, r0 + jn, r1 + jn, r1 + j
                # (d - a) ~ +T, (b - a) ~ +B => (d - a) x (b - a) ~ T x B = -N; reverse => (a, b, c), (a, c, d) gives +N!
                # Check: (b - a) x (d - a) = B x T = +N (outward!). So (a, b, c) and (a, c, d) are outward!
                tris.append((a, b, c))
                tris.append((a, c, d))

        if cap_start:
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                tris.append((idx_s, jn, j))
        if cap_end:
            r_last = (n_rings - 1) * n_sides
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                tris.append((idx_e, r_last + j, r_last + jn))

        t_arr = np.asarray(tris, dtype=np.int32)
        # Recompute exact smooth normals blending taper slope + ellipse curvature
        v_nrms = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, v_nrms, mat_id, part_id, relief=relief, v_uvw=v_uvw, double_sided=False)

    def add_lofted_shell(
        self,
        spine_pts: list[tuple[float, float, float]] | np.ndarray,
        radius_fn: Callable[[float, float], tuple[float, float]],
        mat_id: int,
        part_id: int,
        relief: int = RELIEF_NONE,
        n_rings: int = 18,
        n_sides: int = 24,
        cap_start: bool = True,
        cap_end: bool = True,
        cutout_fn: Callable[[float, float], bool] | None = None,
        double_sided: bool = False,
        axis_mode: str = "world_y",
        rot_mat: np.ndarray | None = None,
    ) -> None:
        """
        Sculpted 3D lofted surface with arbitrary per-(v_t, theta) radial cross-section.
          - axis_mode="world_y": local ring basis is X=(1,0,0), Z=(0,0,1) rotated by rot_mat
            so theta=0 is +X (right), theta=pi/2 is +Z (front face!). Super intuitive for armor,
            pumpkins, slime domes, helmets, gowns, ship hulls, and faces!
          - axis_mode="frenet": uses parallel-transport Frenet frame along spine_pts.
        """
        P, T, N, B, arc = eval_catmull_rom(spine_pts, n_rings)
        ts = np.linspace(0.0, 1.0, n_rings, dtype=np.float32)
        thetas = np.linspace(0.0, math.tau, n_sides, endpoint=False, dtype=np.float32)

        verts = np.zeros((n_rings * n_sides + 2, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)

        if axis_mode == "world_y":
            R_ax = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
            ex = R_ax @ np.array([1.0, 0.0, 0.0], dtype=np.float32)
            ez = R_ax @ np.array([0.0, 0.0, 1.0], dtype=np.float32)
        else:
            ex = ez = None

        avg_r_acc = 0.0
        for i in range(n_rings):
            vt = float(ts[i])
            e1 = ex if axis_mode == "world_y" else N[i]
            e2 = ez if axis_mode == "world_y" else B[i]
            i0 = i * n_sides
            for j in range(n_sides):
                th = float(thetas[j])
                rx, rz = radius_fn(vt, th)
                avg_r_acc += 0.5 * (abs(rx) + abs(rz))
                verts[i0 + j] = P[i] + (math.cos(th) * rx) * e1 + (math.sin(th) * rz) * e2
                v_uvw[i0 + j, 0] = arc[i]
                v_uvw[i0 + j, 1] = th
                v_uvw[i0 + j, 2] = vt

        avg_r = max(1.0, avg_r_acc / float(n_rings * n_sides))
        v_uvw[: n_rings * n_sides, 1] *= avg_r
        v_uvw[: n_rings * n_sides, 2] *= 14.0

        idx_s = n_rings * n_sides
        idx_e = idx_s + 1
        verts[idx_s] = P[0]
        v_uvw[idx_s] = (0.0, 0.0, 0.0)
        verts[idx_e] = P[-1]
        v_uvw[idx_e] = (arc[-1], 0.0, 14.0)

        # Determine winding sign from first ring outward check
        # For world_y with spine going +Y: e1=+X, e2=+Z => e1 x e2 = -Y (so d_theta x d_y = +radial if flipped!)
        ring_mid = P[n_rings // 2]
        a0 = verts[(n_rings // 2) * n_sides]
        b0 = verts[(n_rings // 2) * n_sides + 1]
        d0 = verts[min(n_rings - 1, n_rings // 2 + 1) * n_sides]
        test_n = np.cross(b0 - a0, d0 - a0)
        flip_w = float(np.dot(test_n, a0 - ring_mid)) < 0.0

        tris: list[tuple[int, int, int]] = []
        for i in range(n_rings - 1):
            vt_m = 0.5 * (float(ts[i]) + float(ts[i + 1]))
            r0 = i * n_sides
            r1 = (i + 1) * n_sides
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                if cutout_fn is not None:
                    th_m = float(thetas[j]) + (math.pi / n_sides)
                    if cutout_fn(vt_m, th_m):
                        continue
                a, b, c, d = r0 + j, r0 + jn, r1 + jn, r1 + j
                if flip_w:
                    tris.append((a, c, b))
                    tris.append((a, d, c))
                else:
                    tris.append((a, b, c))
                    tris.append((a, c, d))

        if cap_start:
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                if flip_w:
                    tris.append((idx_s, j, jn))
                else:
                    tris.append((idx_s, jn, j))
        if cap_end:
            rl = (n_rings - 1) * n_sides
            for j in range(n_sides):
                jn = (j + 1) % n_sides
                if flip_w:
                    tris.append((idx_e, rl + jn, rl + j))
                else:
                    tris.append((idx_e, rl + j, rl + jn))

        if not tris:
            return
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=relief, v_uvw=v_uvw, double_sided=double_sided)

    def add_billowing_cloth(
        self,
        top_pts: list[tuple[float, float, float]],
        bot_pts: list[tuple[float, float, float]],
        mat_id: int,
        part_id: int,
        relief: int = RELIEF_NONE,
        belly: float = 4.5,
        belly_dir: tuple[float, float, float] = (0.0, 0.0, -1.0),
        pleat_amp: float = 1.2,
        pleat_freq: int = 4,
        tatter_amp: float = 0.16,
        seed: int = 7,
        n_u: int = 16,
        n_v: int = 12,
        trim_mat: int | None = None,
    ) -> None:
        """
        Smooth-normal wind-bellied curved cloak, robe drape, or tattered pirate sail!
        Zero rectangular OBB boxes — genuine curved cloth camber, folds & scalloped/tattered hem.
        """
        P_top, _, _, _, arc_t = eval_catmull_rom(top_pts, n_u)
        P_bot, _, _, _, _ = eval_catmull_rom(bot_pts, n_u)
        bdir = np.asarray(belly_dir, dtype=np.float32)
        bdir = bdir / max(1e-6, float(np.linalg.norm(bdir)))

        us = np.linspace(0.0, 1.0, n_u, dtype=np.float32)
        vs = np.linspace(0.0, 1.0, n_v, dtype=np.float32)

        verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)

        # Deterministic multi-frequency tatter / scallop hem curve per u
        hem_cut = np.ones(n_u, dtype=np.float32)
        if tatter_amp > 0.0:
            for iu in range(n_u):
                u = float(us[iu])
                w_jag = (
                    0.50 * math.sin(u * math.tau * 3.0 + seed * 1.7)
                    + 0.35 * math.sin(u * math.tau * 7.0 + seed * 3.1)
                    + 0.25 * math.cos(u * math.tau * 11.0 + seed * 0.9)
                )
                hem_cut[iu] = 1.0 - max(0.0, (0.45 + 0.55 * w_jag) * tatter_amp)

        for iv in range(n_v):
            v = float(vs[iv])
            camber = math.sin(v * math.pi) * belly
            pleat_env = math.sin(v * math.pi * 0.85)
            for iu in range(n_u):
                u = float(us[iu])
                u_arch = math.sin(u * math.pi)
                pleat = math.sin(u * math.tau * float(pleat_freq) + v * 1.4 + seed) * pleat_amp * pleat_env
                base = P_top[iu] * (1.0 - v) + P_bot[iu] * v
                disp = (camber * (0.42 + 0.58 * u_arch) + pleat) * bdir
                idx = iv * n_u + iu
                verts[idx] = base + disp
                v_uvw[idx] = (arc_t[iu], v * 28.0, u * 16.0)

        main_tris: list[tuple[int, int, int]] = []
        trim_tris: list[tuple[int, int, int]] = []
        for iv in range(n_v - 1):
            v_mid = 0.5 * (float(vs[iv]) + float(vs[iv + 1]))
            for iu in range(n_u - 1):
                h_lim = 0.5 * (float(hem_cut[iu]) + float(hem_cut[iu + 1]))
                if v_mid > h_lim:
                    continue
                a = iv * n_u + iu
                b = a + 1
                c = a + n_u + 1
                d = a + n_u
                is_trim = (
                    trim_mat is not None
                    and (v_mid > h_lim - 0.14 or iu == 0 or iu == n_u - 2)
                )
                target = trim_tris if is_trim else main_tris
                target.append((a, b, c))
                target.append((a, c, d))

        all_t = np.asarray(main_tris + trim_tris, dtype=np.int32)
        if len(all_t) == 0:
            return
        vn = _compute_smooth_vertex_normals(verts, all_t)
        if main_tris:
            self.add_smooth_mesh(
                verts, np.asarray(main_tris, dtype=np.int32), vn, mat_id, part_id,
                relief=relief, v_uvw=v_uvw, double_sided=True,
            )
        if trim_tris and trim_mat is not None:
            self.add_smooth_mesh(
                verts, np.asarray(trim_tris, dtype=np.int32), vn, trim_mat, part_id,
                relief=RELIEF_NONE, v_uvw=v_uvw, double_sided=True,
            )

    def add_toothed_gear_ring(
        self,
        center: tuple[float, float, float],
        r_inner: float,
        r_outer: float,
        thickness: float,
        n_teeth: int,
        n_spokes: int,
        mat_id: int,
        part_id: int,
        rot_mat: np.ndarray | None = None,
        phase_rad: float = 0.0,
        relief: int = RELIEF_FLUTED_ARMOR,
    ) -> None:
        """True sculpted clockwork / astrolabe gear wheel with protruding gear teeth & spokes."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)
        rm = 0.5 * (r_inner + r_outer)
        rw = max(0.7, 0.5 * (r_outer - r_inner))
        n_seg = max(24, n_teeth * 2)
        ring_pts = []
        for i in range(n_seg + 1):
            a = phase_rad + i * math.tau / n_seg
            p = c + R @ np.array([math.cos(a) * rm, math.sin(a) * rm, 0.0], dtype=np.float32)
            ring_pts.append((float(p[0]), float(p[1]), float(p[2])))
        self.add_spline_tube(
            ring_pts, rw, thickness * 0.55, mat_id=mat_id, part_id=part_id,
            relief=relief, n_rings=n_seg + 1, n_sides=8, cap_start=False, cap_end=False,
        )
        # Protruding beveled gear teeth around perimeter
        for ti in range(n_teeth):
            a = phase_rad + ti * math.tau / n_teeth
            p0 = c + R @ np.array([math.cos(a) * (r_outer - 0.5), math.sin(a) * (r_outer - 0.5), 0.0], dtype=np.float32)
            p1 = c + R @ np.array([math.cos(a) * (r_outer + thickness * 1.15), math.sin(a) * (r_outer + thickness * 1.15), 0.0], dtype=np.float32)
            self.sculpt_capsule(
                (float(p0[0]), float(p0[1]), float(p0[2])),
                (float(p1[0]), float(p1[1]), float(p1[2])),
                thickness * 0.62, thickness * 0.42, mat_id, part_id, flat_caps=True,
            )
        # Internal spokes
        for si in range(n_spokes):
            a = phase_rad + si * math.tau / n_spokes
            p0 = c + R @ np.array([math.cos(a) * (r_inner * 0.25), math.sin(a) * (r_inner * 0.25), 0.0], dtype=np.float32)
            p1 = c + R @ np.array([math.cos(a) * (r_inner + 0.5), math.sin(a) * (r_inner + 0.5), 0.0], dtype=np.float32)
            self.sculpt_capsule(
                (float(p0[0]), float(p0[1]), float(p0[2])),
                (float(p1[0]), float(p1[1]), float(p1[2])),
                thickness * 0.45, thickness * 0.35, mat_id, part_id,
            )

    # ------------------------------------------------------------------
    # 5 DEDICATED SCULPTED WING & FIN BUILDERS (ZERO DIAMOND TRIANGLES!)
    # ------------------------------------------------------------------

    def _add_single_feather(
        self,
        p0: np.ndarray,
        p_mid: np.ndarray,
        p_tip: np.ndarray,
        width: float,
        mat_id: int,
        part_id: int,
        normal_hint: np.ndarray,
        relief: int = RELIEF_FEATHER_BARBS,
    ) -> None:
        """Sculpted curved individual feather vane with asymmetric taper & smooth camber."""
        P, T, _, _, arc = eval_catmull_rom([tuple(p0), tuple(p_mid), tuple(p_tip)], 7)
        # Build 3-column feather strip (left edge, central cambered rachis, right edge)
        nh = normal_hint / max(1e-6, float(np.linalg.norm(normal_hint)))
        verts = np.zeros((7 * 3, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for i in range(7):
            t = i / 6.0
            # Realistic teardrop feather profile: narrow base, broad middle, sharp tapered tip
            w_prof = width * (math.sin(t * math.pi) ** 0.68) * (1.12 - 0.32 * t)
            side_v = np.cross(T[i], nh)
            slen = float(np.linalg.norm(side_v))
            if slen < 1e-4:
                side_v = np.array([0.0, 1.0, 0.0], dtype=np.float32)
            else:
                side_v = side_v / slen
            arch = nh * (w_prof * 0.24)
            verts[i * 3 + 0] = P[i] - side_v * (w_prof * 0.62)
            verts[i * 3 + 1] = P[i] + arch
            verts[i * 3 + 2] = P[i] + side_v * (w_prof * 0.95)
            v_uvw[i * 3 + 0] = (arc[i], -w_prof, t * 10.0)
            v_uvw[i * 3 + 1] = (arc[i], 0.0, t * 10.0)
            v_uvw[i * 3 + 2] = (arc[i], w_prof, t * 10.0)

        tris = []
        for i in range(6):
            r0, r1 = i * 3, (i + 1) * 3
            tris.extend([
                (r0, r0 + 1, r1 + 1), (r0, r1 + 1, r1),
                (r0 + 1, r0 + 2, r1 + 2), (r0 + 1, r1 + 2, r1 + 1),
            ])
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, vn, mat_id, part_id, relief=relief, v_uvw=v_uvw, double_sided=True)

    def add_feathered_wing(
        self,
        root: tuple[float, float, float],
        shoulder: tuple[float, float, float],
        tip: tuple[float, float, float],
        side: float,
        mat_covert: int,
        mat_primary: int,
        mat_tip: int,
        part_base: int,
        spread: float = 1.0,
        flap_z: float = 0.0,
        n_feathers: int = 9,
        feather_len: float = 16.0,
        feather_width: float = 2.6,
        down_vec: tuple[float, float, float] = (0.0, -1.0, -0.25),
    ) -> None:
        """
        True layered anatomical feathered wing:
          - Curved muscular covert leading-edge bone arch
          - Upper tier of overlapping secondary covert feathers
          - Lower tier of fanned curved primary flight feathers (each with distinct part_id for crisp feather AO!)
        """
        r_p = np.asarray(root, dtype=np.float32)
        s_p = np.asarray(shoulder, dtype=np.float32)
        t_p = np.asarray(tip, dtype=np.float32)
        # Apply spread & flap cleanly around root
        s_p = r_p + (s_p - r_p) * np.array([spread, 1.0, 1.0], dtype=np.float32) + np.array([0.0, 0.0, flap_z * 0.45], dtype=np.float32)
        t_p = r_p + (t_p - r_p) * np.array([spread, 1.0, 1.0], dtype=np.float32) + np.array([0.0, 0.0, flap_z], dtype=np.float32)

        # Leading-edge curved wing arm & covert bar
        self.add_spline_tube(
            [tuple(r_p), tuple(s_p), tuple(t_p)],
            [2.4, 2.0, 0.85], [1.9, 1.5, 0.65],
            mat_id=mat_covert, part_id=part_base, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=10,
        )

        P_arm, T_arm, _, _, _ = eval_catmull_rom([tuple(r_p), tuple(s_p), tuple(t_p)], n_feathers)
        d_dir = np.asarray(down_vec, dtype=np.float32)
        d_dir = d_dir / max(1e-6, float(np.linalg.norm(d_dir)))
        n_hint = np.array([0.0, 0.15, 0.98], dtype=np.float32)

        for fi in range(n_feathers):
            u = fi / max(1, n_feathers - 1)
            # Primaries at outer tip fan outward & longer; secondaries near root hang downward
            fan_dir = d_dir * (1.0 - 0.58 * u) + T_arm[fi] * (0.25 + 0.72 * u) + np.array([side * 0.28 * u, -0.15 * (1.0 - u), -0.18], dtype=np.float32)
            fan_dir = fan_dir / max(1e-6, float(np.linalg.norm(fan_dir)))
            flen = feather_len * (0.58 + 0.52 * math.sin(min(1.0, u * 1.15) * math.pi * 0.78))
            p0 = P_arm[fi]
            p_mid = p0 + fan_dir * (flen * 0.54) + np.array([0.0, 0.0, 0.9], dtype=np.float32)
            p_end = p0 + fan_dir * flen + np.array([side * 1.1, -1.2, -1.2], dtype=np.float32)
            f_mat = mat_tip if fi >= n_feathers - 2 else (mat_primary if fi >= 2 else mat_covert)
            self._add_single_feather(
                p0, p_mid, p_end, feather_width * (0.88 + 0.24 * (1.0 - abs(u - 0.55))),
                f_mat, part_base + 1 + (fi % 4), n_hint, relief=RELIEF_FEATHER_BARBS,
            )
            # Upper covert overlapping shorter feather tier
            if fi < n_feathers - 1:
                c_end = p0 + fan_dir * (flen * 0.50) + np.array([0.0, 0.3, 1.1], dtype=np.float32)
                c_mid = 0.5 * (p0 + c_end) + np.array([0.0, 0.2, 0.6], dtype=np.float32)
                self._add_single_feather(
                    p0 + np.array([0.0, 0.0, 0.6], dtype=np.float32), c_mid, c_end,
                    feather_width * 0.92, mat_covert, part_base + 5 + (fi % 2), n_hint, relief=RELIEF_FEATHER_BARBS,
                )

    def add_demon_bat_wing(
        self,
        root: tuple[float, float, float],
        elbow: tuple[float, float, float],
        wrist: tuple[float, float, float],
        side: float,
        mat_bone: int,
        mat_membrane: int,
        mat_claw: int,
        part_base: int,
        spread: float = 1.0,
        flap_z: float = 0.0,
        scale: float = 1.0,
    ) -> None:
        """
        Anatomical 4-fingered webbed Bat-Demon Wing:
          - Muscular wing arm + sharp wrist thumb-claw spur
          - 4 curved elongated phalangeal wing-bones
          - 4 deeply scalloped concave stretched leathery wing membranes between fingers!
        """
        r_p = np.asarray(root, dtype=np.float32)
        e_p = r_p + (np.asarray(elbow, dtype=np.float32) - r_p) * np.array([spread, 1.0, 1.0], dtype=np.float32) + np.array([0.0, 0.0, flap_z * 0.4], dtype=np.float32)
        w_p = r_p + (np.asarray(wrist, dtype=np.float32) - r_p) * np.array([spread, 1.0, 1.0], dtype=np.float32) + np.array([0.0, 0.0, flap_z], dtype=np.float32)

        # Wing arm bone
        self.add_spline_tube(
            [tuple(r_p), tuple(e_p), tuple(w_p)],
            [2.4 * scale, 2.0 * scale, 1.5 * scale], None,
            mat_id=mat_bone, part_id=part_base, relief=RELIEF_BONE_VEIN, n_rings=10, n_sides=10,
        )
        # Sharp curved thumb claw at wrist apex
        claw_mid = w_p + np.array([side * 1.4 * scale, 4.2 * scale, 1.8 * scale], dtype=np.float32)
        claw_tip = w_p + np.array([side * 3.8 * scale, 6.2 * scale, 4.2 * scale], dtype=np.float32)
        self.add_spline_tube(
            [tuple(w_p), tuple(claw_mid), tuple(claw_tip)],
            [1.35 * scale, 0.85 * scale, 0.22 * scale], None,
            mat_id=mat_claw, part_id=part_base + 1, n_rings=7, n_sides=8,
        )

        # 4 elongated curved bat finger ribs radiating from wrist
        finger_offsets = [
            (np.array([side * 14.5, 4.5, -3.5]), np.array([side * 25.0, -3.5, -8.0])),
            (np.array([side * 12.5, -3.0, -2.5]), np.array([side * 21.0, -15.5, -6.0])),
            (np.array([side * 7.5, -9.5, -1.8]), np.array([side * 12.5, -24.5, -4.5])),
            (np.array([side * 1.8, -12.0, -1.2]), np.array([side * 3.0, -25.0, -3.0])),
        ]
        # Body flank anchor for innermost patagium membrane
        flank_p = r_p + np.array([side * 1.0 * scale, -18.5 * scale, -1.5 * scale], dtype=np.float32)
        finger_curves: list[np.ndarray] = []

        for fi, (m_off, t_off) in enumerate(finger_offsets):
            fm = w_p + m_off.astype(np.float32) * np.array([spread * scale, scale, scale], dtype=np.float32) + np.array([0.0, 0.0, flap_z * 0.4], dtype=np.float32)
            ft = w_p + t_off.astype(np.float32) * np.array([spread * scale, scale, scale], dtype=np.float32) + np.array([0.0, 0.0, flap_z * 0.75], dtype=np.float32)
            P_f, _, _, _, _ = eval_catmull_rom([tuple(w_p), tuple(fm), tuple(ft)], 8)
            finger_curves.append(P_f)
            self.add_spline_tube(
                [tuple(w_p), tuple(fm), tuple(ft)],
                [1.15 * scale, 0.72 * scale, 0.25 * scale], None,
                mat_id=mat_bone, part_id=part_base + 2, n_rings=8, n_sides=8,
            )

        # Add flank edge curve from wrist->elbow->flank for innermost membrane panel
        P_flank, _, _, _, _ = eval_catmull_rom([tuple(w_p), tuple(e_p + np.array([0.0, -6.0 * scale, -1.0])), tuple(flank_p)], 8)
        finger_curves.append(P_flank)

        # Stretched concave scalloped membranes between consecutive finger curves!
        n_u = 7
        n_v = 8
        for pi in range(4):
            cA = finger_curves[pi]
            cB = finger_curves[pi + 1]
            verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
            v_uvw = np.zeros_like(verts)
            for iv in range(n_v):
                v = iv / float(n_v - 1)
                for iu in range(n_u):
                    u = iu / float(n_u - 1)
                    # Parabolic scalloped notch near the trailing edge (v -> 1.0)!
                    scallop = (v * v) * math.sin(u * math.pi) * 0.28
                    v_eff = max(0.0, v - scallop)
                    # Interpolate along curves at v_eff
                    fv = v_eff * (n_v - 1)
                    k0 = min(n_v - 2, int(fv))
                    fk = fv - k0
                    pa = cA[k0] * (1.0 - fk) + cA[k0 + 1] * fk
                    pb = cB[k0] * (1.0 - fk) + cB[k0 + 1] * fk
                    p_mix = pa * (1.0 - u) + pb * u
                    # Subtle taut aerodynamic dome camber
                    p_mix = p_mix + np.array([0.0, 0.0, math.sin(u * math.pi) * math.sin(v * math.pi) * 1.4 * scale], dtype=np.float32)
                    verts[iv * n_u + iu] = p_mix
                    v_uvw[iv * n_u + iu] = (v * 20.0, u * 12.0, pi * 4.0)

            tris = []
            for iv in range(n_v - 1):
                for iu in range(n_u - 1):
                    a = iv * n_u + iu
                    tris.append((a, a + 1, a + n_u + 1))
                    tris.append((a, a + n_u + 1, a + n_u))
            t_arr = np.asarray(tris, dtype=np.int32)
            vn = _compute_smooth_vertex_normals(verts, t_arr)
            self.add_smooth_mesh(
                verts, t_arr, vn, mat_membrane, part_base + 3,
                relief=RELIEF_BONE_VEIN, v_uvw=v_uvw, double_sided=True,
            )

    def add_monarch_stained_wing(
        self,
        root: tuple[float, float, float],
        side: float,
        spread: float,
        flap_z: float,
        mat_vein: int,
        mat_upper: int,
        mat_lower: int,
        mat_glow: int,
        part_base: int,
        scale: float = 1.0,
    ) -> None:
        """
        Empress of Light-style Scalloped 4-Lobed Monarch / Swallowtail Stained-Glass Butterfly Wing:
          - Smooth scalloped curved upper forewing & swallowtail lower hindwing silhouettes
          - Raised 3D dark vein frame & radiating cell veins
          - Glowing stained-glass eye-spots inside wing lobes (ZERO flat purple diamond polygon!)
        """
        r_p = np.asarray(root, dtype=np.float32)

        def _make_wing_lobe(contour_2d: list[tuple[float, float]], mat_cell: int, z_bow: float, p_id: int, is_upper: bool) -> None:
            # Build polar fan mesh from root -> smooth curved scalloped rim (3 radial rings x N perimeter samples)
            n_c = len(contour_2d)
            # Smooth contour via periodic-style dense sampling
            c_pts = np.asarray(contour_2d, dtype=np.float32)
            # Subdivide segments smoothly
            sub_pts: list[np.ndarray] = []
            for idx in range(n_c - 1):
                pA, pB = c_pts[idx], c_pts[idx + 1]
                for sk in range(3):
                    t = sk / 3.0
                    sub_pts.append(pA * (1.0 - t) + pB * t)
            sub_pts.append(c_pts[-1])
            rim = np.asarray(sub_pts, dtype=np.float32)
            nr = len(rim)
            n_rad = 5
            verts = np.zeros((n_rad * nr, 3), dtype=np.float32)
            v_uvw = np.zeros_like(verts)
            for ir in range(n_rad):
                fr = ir / float(n_rad - 1)
                for ic in range(nr):
                    lx = rim[ic, 0] * fr * side * spread * scale
                    ly = rim[ic, 1] * fr * scale
                    lz = (-abs(lx) * 0.24 + math.sin(fr * math.pi) * z_bow + fr * flap_z) * scale
                    verts[ir * nr + ic] = r_p + np.array([lx, ly, lz], dtype=np.float32)
                    v_uvw[ir * nr + ic] = (fr * 22.0, ic * 1.4, 1.0 if is_upper else 0.0)

            cell_tris = []
            rim_tris = []
            for ir in range(n_rad - 1):
                for ic in range(nr - 1):
                    a = ir * nr + ic
                    b = a + 1
                    c = a + nr + 1
                    d = a + nr
                    tgt = rim_tris if ir == n_rad - 2 else cell_tris
                    tgt.append((a, b, c))
                    tgt.append((a, c, d))

            all_t = np.asarray(cell_tris + rim_tris, dtype=np.int32)
            vn = _compute_smooth_vertex_normals(verts, all_t)
            if cell_tris:
                self.add_smooth_mesh(verts, np.asarray(cell_tris, dtype=np.int32), vn, mat_cell, p_id, relief=RELIEF_BROCADE, v_uvw=v_uvw, double_sided=True)
            if rim_tris:
                self.add_smooth_mesh(verts, np.asarray(rim_tris, dtype=np.int32), vn, mat_vein, p_id, relief=RELIEF_NONE, v_uvw=v_uvw, double_sided=True)

            # Radiating stained-glass dark chitin veins + glowing outer eye-spot gems!
            for vi in (0, nr // 4, nr // 2, (3 * nr) // 4, nr - 1):
                p0 = verts[vi]
                pm = verts[(n_rad // 2) * nr + vi] + np.array([0.0, 0.0, 0.55 * scale], dtype=np.float32)
                pe = verts[(n_rad - 1) * nr + vi]
                self.add_spline_tube(
                    [tuple(p0), tuple(pm), tuple(pe)],
                    [0.95 * scale, 0.65 * scale, 0.42 * scale], None,
                    mat_id=mat_vein, part_id=p_id + 1, n_rings=6, n_sides=6,
                )
            # Glowing eyespot jewels nestled inside the stained-glass wing cells
            for ei in (nr // 3, (2 * nr) // 3):
                ep = verts[(n_rad - 2) * nr + ei] + np.array([0.0, 0.0, 0.5 * scale], dtype=np.float32)
                self.sculpt_ellipsoid(
                    (float(ep[0]), float(ep[1]), float(ep[2])),
                    (2.0 * scale, 2.3 * scale, 1.3 * scale), mat_glow, p_id + 2,
                )

        # Forewing scalloped Monarch arch contour (x_out, y_rel)
        upper_c = [
            (4.0, 12.0), (14.0, 21.0), (26.0, 24.5), (34.5, 22.0),
            (37.5, 16.0), (34.0, 11.0), (35.5, 6.5), (30.0, 2.5),
            (23.5, -0.5), (14.0, -2.5), (4.0, -1.5),
        ]
        # Hindwing scalloped Swallowtail contour with graceful trailing tail streamer!
        lower_c = [
            (4.0, -2.0), (18.0, -2.5), (27.5, -6.5), (26.0, -13.0),
            (21.5, -18.5), (24.0, -27.5), (18.5, -26.0), (15.5, -19.5),
            (10.5, -22.5), (5.5, -17.0), (2.5, -10.0),
        ]
        _make_wing_lobe(upper_c, mat_upper, 2.6, part_base, True)
        _make_wing_lobe(lower_c, mat_lower, 1.8, part_base + 3, False)

    def add_veined_insect_wing(
        self,
        root: tuple[float, float, float],
        tip: tuple[float, float, float],
        width: float,
        side: float,
        mat_membrane: int,
        mat_vein: int,
        part_base: int,
        arch_z: float = 2.0,
    ) -> None:
        """Curved teardrop crystal wasp wing with costal arch and branching raised veins."""
        r_p = np.asarray(root, dtype=np.float32)
        t_p = np.asarray(tip, dtype=np.float32)
        mid = 0.5 * (r_p + t_p) + np.array([0.0, width * 0.25, arch_z], dtype=np.float32)
        P, T, _, _, arc = eval_catmull_rom([tuple(r_p), tuple(mid), tuple(t_p)], 9)
        up = np.array([0.0, 0.2, 0.98], dtype=np.float32)

        verts = np.zeros((9 * 3, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for i in range(9):
            t = i / 8.0
            # Narrow insect wing root -> broad translucent blade -> rounded tip
            w_t = width * (math.sin(t * math.pi) ** 0.58) * (0.55 + 0.65 * t)
            lat = np.cross(T[i], up)
            llen = float(np.linalg.norm(lat))
            lat = lat / max(1e-5, llen)
            if float(lat[1]) > 0.0:
                lat = -lat
            verts[i * 3 + 0] = P[i] - lat * (w_t * 0.28)
            verts[i * 3 + 1] = P[i] + up * (w_t * 0.14)
            verts[i * 3 + 2] = P[i] + lat * (w_t * 0.92)
            v_uvw[i * 3 + 0] = (arc[i], -w_t, t * 10.0)
            v_uvw[i * 3 + 1] = (arc[i], 0.0, t * 10.0)
            v_uvw[i * 3 + 2] = (arc[i], w_t, t * 10.0)

        tris = []
        for i in range(8):
            r0, r1 = i * 3, (i + 1) * 3
            tris.extend([
                (r0, r0 + 1, r1 + 1), (r0, r1 + 1, r1),
                (r0 + 1, r0 + 2, r1 + 2), (r0 + 1, r1 + 2, r1 + 1),
            ])
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, vn, mat_membrane, part_base, relief=RELIEF_FEATHER_BARBS, v_uvw=v_uvw, double_sided=True)
        # Costal leading-edge vein & central branching crystal vein
        self.add_spline_tube(
            [tuple(verts[0]), tuple(verts[12]), tuple(verts[24])],
            [0.85, 0.65, 0.35], None, mat_id=mat_vein, part_id=part_base + 1, n_rings=7, n_sides=6,
        )
        self.add_spline_tube(
            [tuple(verts[1]), tuple(verts[13]), tuple(verts[23])],
            [0.65, 0.50, 0.25], None, mat_id=mat_vein, part_id=part_base + 1, n_rings=6, n_sides=6,
        )

    def add_webbed_fin(
        self,
        root_pts: list[tuple[float, float, float]],
        ray_tips: list[tuple[float, float, float]],
        mat_ray: int,
        mat_web: int,
        part_base: int,
        scallop: float = 0.24,
        ray_r0: float = 1.0,
        ray_r1: float = 0.28,
    ) -> None:
        """Spiny Sea-Dragon / Wyrm webbed fin with scalloped membrane stretched between curved rays."""
        n_r = min(len(root_pts), len(ray_tips))
        if n_r < 2:
            return
        roots = np.asarray(root_pts[:n_r], dtype=np.float32)
        tips = np.asarray(ray_tips[:n_r], dtype=np.float32)

        for i in range(n_r):
            mid = 0.5 * (roots[i] + tips[i]) + np.array([0.0, 0.5, -0.5], dtype=np.float32)
            self.add_spline_tube(
                [tuple(roots[i]), tuple(mid), tuple(tips[i])],
                [ray_r0, 0.55 * (ray_r0 + ray_r1), ray_r1], None,
                mat_id=mat_ray, part_id=part_base, n_rings=6, n_sides=6,
            )

        # Scalloped webbing between adjacent fin rays
        n_u = 6
        n_v = 5
        for i in range(n_r - 1):
            verts = np.zeros((n_v * n_u, 3), dtype=np.float32)
            v_uvw = np.zeros_like(verts)
            for iv in range(n_v):
                v = iv / float(n_v - 1)
                for iu in range(n_u):
                    u = iu / float(n_u - 1)
                    v_eff = max(0.0, v - (v * v) * math.sin(u * math.pi) * scallop)
                    pa = roots[i] * (1.0 - v_eff) + tips[i] * v_eff
                    pb = roots[i + 1] * (1.0 - v_eff) + tips[i + 1] * v_eff
                    verts[iv * n_u + iu] = pa * (1.0 - u) + pb * u
                    v_uvw[iv * n_u + iu] = (v * 14.0, (i + u) * 6.0, 0.0)
            tris = []
            for iv in range(n_v - 1):
                for iu in range(n_u - 1):
                    a = iv * n_u + iu
                    tris.append((a, a + 1, a + n_u + 1))
                    tris.append((a, a + n_u + 1, a + n_u))
            t_arr = np.asarray(tris, dtype=np.int32)
            vn = _compute_smooth_vertex_normals(verts, t_arr)
            self.add_smooth_mesh(verts, t_arr, vn, mat_web, part_base + 1, relief=RELIEF_FEATHER_BARBS, v_uvw=v_uvw, double_sided=True)

    # ------------------------------------------------------------------
    # ORNATE WEAPON, CROWN & ARCHITECTURE HELPERS
    # ------------------------------------------------------------------

    def add_ornate_blade(
        self,
        hilt_pos: tuple[float, float, float],
        tip_pos: tuple[float, float, float],
        width: float,
        thickness: float,
        mat_blade: int,
        mat_fuller: int,
        mat_guard: int,
        part_id: int,
        side_hint: tuple[float, float, float] = (0.0, 0.0, 1.0),
        guard_span: float = 1.8,
        curve_bow: float = 0.0,
    ) -> None:
        """
        Smooth-beveled ornate greatsword / glaive / scythe blade with glowing central blood-fuller,
        sculpted curved crossguard, grip, and pommel jewel.
        """
        p0 = np.asarray(hilt_pos, dtype=np.float32)
        p1 = np.asarray(tip_pos, dtype=np.float32)
        axis = p1 - p0
        blen = float(np.linalg.norm(axis))
        if blen < 1.0:
            return
        d = axis / blen
        sh = np.asarray(side_hint, dtype=np.float32)
        w_dir = np.cross(d, sh)
        if float(np.linalg.norm(w_dir)) < 1e-4:
            w_dir = np.cross(d, np.array([1.0, 0.0, 0.0], dtype=np.float32))
        w_dir = w_dir / max(1e-5, float(np.linalg.norm(w_dir)))
        th_dir = np.cross(d, w_dir)
        th_dir = th_dir / max(1e-5, float(np.linalg.norm(th_dir)))

        # Sculpted pommel & grip behind hilt
        pommel = p0 - d * (blen * 0.22)
        self.sculpt_capsule(tuple(pommel), tuple(p0), thickness * 0.72, thickness * 0.85, mat_guard, part_id)
        self.sculpt_ellipsoid(tuple(pommel), (thickness * 1.15, thickness * 1.15, thickness * 1.15), mat_guard, part_id)

        # Swept winged crossguard
        if guard_span > 0.1:
            g_l = p0 - w_dir * (width * guard_span) + d * (width * 0.45)
            g_r = p0 + w_dir * (width * guard_span) + d * (width * 0.45)
            self.add_spline_tube(
                [tuple(g_l), tuple(p0), tuple(g_r)],
                [thickness * 0.55, thickness * 1.25, thickness * 0.55], None,
                mat_id=mat_guard, part_id=part_id, n_rings=9, n_sides=8,
            )
            self.sculpt_ellipsoid(tuple(p0 + d * 0.4), (thickness * 1.48, thickness * 1.48, thickness * 1.48), mat_fuller, part_id)

        # Smooth-beveled double-edged blade loft (diamond cross-section with crisp central fuller spine!)
        n_s = 11
        verts = np.zeros((n_s * 4, 3), dtype=np.float32)
        v_uvw = np.zeros_like(verts)
        for i in range(n_s):
            t = i / float(n_s - 1)
            # Graceful leaf-sword / greatsword taper with slight flared fuller belly
            w_t = width * (0.82 + 0.34 * math.sin(min(1.0, t * 1.18) * math.pi * 0.85)) * (1.0 - max(0.0, (t - 0.72) / 0.28) ** 1.35)
            w_t = max(0.18, w_t)
            th_t = thickness * (1.0 - 0.65 * t)
            c_i = p0 + d * (t * blen) + w_dir * (math.sin(t * math.pi) * curve_bow)
            verts[i * 4 + 0] = c_i - w_dir * w_t
            verts[i * 4 + 1] = c_i + th_dir * th_t
            verts[i * 4 + 2] = c_i + w_dir * w_t
            verts[i * 4 + 3] = c_i - th_dir * th_t
            for k in range(4):
                v_uvw[i * 4 + k] = (t * blen, k * 2.5, 0.0)

        tris = []
        for i in range(n_s - 1):
            r0, r1 = i * 4, (i + 1) * 4
            for k in range(4):
                kn = (k + 1) % 4
                tris.append((r0 + k, r0 + kn, r1 + kn))
                tris.append((r0 + k, r1 + kn, r1 + k))
        t_arr = np.asarray(tris, dtype=np.int32)
        vn = _compute_smooth_vertex_normals(verts, t_arr)
        self.add_smooth_mesh(verts, t_arr, vn, mat_blade, part_id, relief=RELIEF_FLUTED_ARMOR, v_uvw=v_uvw, double_sided=True)

        # Glowing central rune fuller strip proud of blade surface along inner 78% (N=Z depth > thickness, B=X width slim!)
        f_mid = p0 + d * (blen * 0.40) + w_dir * (math.sin(0.40 * math.pi) * curve_bow)
        f_end = p0 + d * (blen * 0.78) + w_dir * (math.sin(0.78 * math.pi) * curve_bow)
        self.add_spline_tube(
            [tuple(p0 + d * (blen * 0.06)), tuple(f_mid), tuple(f_end)],
            [thickness * 1.24, thickness * 1.12, thickness * 0.48],
            [thickness * 0.56, thickness * 0.48, thickness * 0.24],
            mat_id=mat_fuller, part_id=part_id, n_rings=8, n_sides=6,
        )

    def add_crown_filigree(
        self,
        center: tuple[float, float, float],
        radius: float,
        height: float,
        n_arches: int,
        mat_gold: int,
        mat_velvet: int,
        mat_gem: int,
        part_base: int,
        rot_mat: np.ndarray | None = None,
    ) -> None:
        """True sculpted 3D Imperial Filigree Crown with velvet dome, arched ribs & cut gems."""
        R = np.eye(3, dtype=np.float32) if rot_mat is None else np.asarray(rot_mat, dtype=np.float32)
        c = np.asarray(center, dtype=np.float32)

        def pt(x: float, y: float, z: float) -> tuple[float, float, float]:
            v = c + R @ np.array([x, y, z], dtype=np.float32)
            return (float(v[0]), float(v[1]), float(v[2]))

        # Sculpted velvet imperial cushion dome inside crown
        self.sculpt_ellipsoid(
            pt(0.0, height * 0.42, 0.0),
            (radius * 0.92, height * 0.58, radius * 0.92),
            mat_velvet, part_base, local_rot=R, clip_y_local=(-height * 0.35, height * 0.65),
        )
        # Fluted gold circlet band
        self.add_lofted_shell(
            [pt(0.0, 0.0, 0.0), pt(0.0, height * 0.18, 0.0), pt(0.0, height * 0.36, 0.0)],
            lambda vt, th: (radius * (0.98 + 0.12 * vt), radius * (0.98 + 0.12 * vt)),
            mat_gold, part_base + 1, relief=RELIEF_FLUTED_ARMOR, n_rings=6, n_sides=20,
            cap_start=False, cap_end=False, double_sided=True, rot_mat=R,
        )
        # Arched filigree crown ribs meeting at royal orb apex + spire tips
        apex = pt(0.0, height * 1.12, 0.0)
        for ai in range(n_arches):
            a = ai * math.tau / n_arches
            ca, sa = math.cos(a), math.sin(a)
            p_base = pt(ca * radius * 1.05, height * 0.34, sa * radius * 1.05)
            p_flare = pt(ca * radius * 1.24, height * 0.86, sa * radius * 1.24)
            p_arch = pt(ca * radius * 0.62, height * 1.15, sa * radius * 0.62)
            self.add_spline_tube(
                [p_base, p_flare, p_arch, apex],
                [1.15, 0.95, 0.72, 0.55], None,
                mat_id=mat_gold, part_id=part_base + 2, n_rings=10, n_sides=8,
            )
            # Pointed fleur-de-lis spire + cut gem on alternating circlet arches
            self.sculpt_ellipsoid(
                pt(ca * radius * 1.14, height * 0.22, sa * radius * 1.14),
                (1.25, 1.45, 1.25), mat_gem if ai % 2 == 0 else mat_velvet, part_base + 3, local_rot=R,
            )
            if ai % 2 == 0:
                self.sculpt_ellipsoid(
                    pt(ca * radius * 1.28, height * 0.96, sa * radius * 1.28),
                    (1.3, 1.5, 1.3), mat_gem, part_base + 3, local_rot=R,
                )
        # Imperial Monde orb & cross finial at crown apex
        self.sculpt_ellipsoid(pt(0.0, height * 1.22, 0.0), (2.4, 2.4, 2.4), mat_gem, part_base + 4, local_rot=R)
        self.sculpt_capsule(pt(0.0, height * 1.32, 0.0), pt(0.0, height * 1.66, 0.0), 0.72, 0.55, mat_gold, part_base + 4)
        self.sculpt_capsule(pt(-1.8, height * 1.50, 0.0), pt(1.8, height * 1.50, 0.0), 0.60, 0.60, mat_gold, part_base + 4)


class SculptScene(SculptBuffer):
    """
    Build a boss's 3D sculptural geometry ONCE per animation column, then render across all
    24 (8 Yaw x 3 Pitch) camera angles via render_to(buf) — 10x+ faster with bit-identical output!
    """

    def __init__(self) -> None:
        super().__init__(2, 2)
        self._ops: list[tuple] = []

    def sculpt_ellipsoid(
        self,
        center: tuple[float, float, float],
        radii: tuple[float, float, float],
        mat_id: int,
        part_id: int,
        local_rot: np.ndarray | None = None,
        clip_y_local: tuple[float, float] | None = None,
        relief: int = RELIEF_NONE,
        uvw_scale: float = 1.0,
        uvw_offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
    ) -> None:
        self._ops.append((0, center, radii, mat_id, part_id, local_rot, clip_y_local, relief, uvw_scale, uvw_offset))

    def sculpt_capsule(
        self,
        p0: tuple[float, float, float],
        p1: tuple[float, float, float],
        r0: float,
        r1: float,
        mat_id: int,
        part_id: int,
        flat_caps: bool = False,
        relief: int = RELIEF_NONE,
        uvw_offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
    ) -> None:
        self._ops.append((1, p0, p1, r0, r1, mat_id, part_id, flat_caps, relief, uvw_offset))

    def add_smooth_mesh(
        self,
        verts: np.ndarray,
        tris: np.ndarray,
        v_normals: np.ndarray | None,
        mat_id: int,
        part_id: int,
        relief: int = RELIEF_NONE,
        v_uvw: np.ndarray | None = None,
        double_sided: bool = False,
    ) -> None:
        if len(tris) == 0:
            return
        v_arr = np.asarray(verts, dtype=np.float32)
        t_arr = np.asarray(tris, dtype=np.int32)
        vn_arr = _compute_smooth_vertex_normals(v_arr, t_arr) if v_normals is None else np.asarray(v_normals, dtype=np.float32)
        uvw_arr = v_arr if v_uvw is None else np.asarray(v_uvw, dtype=np.float32)
        self._ops.append((2, v_arr, t_arr, vn_arr, mat_id, part_id, relief, uvw_arr, double_sided))

    def render_to(self, buf: SculptBuffer) -> None:
        for op in self._ops:
            kind = op[0]
            if kind == 2:
                buf.add_smooth_mesh(op[1], op[2], op[3], op[4], op[5], relief=op[6], v_uvw=op[7], double_sided=op[8])
            elif kind == 0:
                buf.sculpt_ellipsoid(op[1], op[2], op[3], op[4], local_rot=op[5], clip_y_local=op[6], relief=op[7], uvw_scale=op[8], uvw_offset=op[9])
            else:
                buf.sculpt_capsule(op[1], op[2], op[3], op[4], op[5], op[6], flat_caps=op[7], relief=op[8], uvw_offset=op[9])


# ------------------------------------------------------------------
# VECTORIZED 3D SURFACE-RELIEF SHADER & SELECTIVE OUTLINE PASS
# ------------------------------------------------------------------

def _eval_3d_relief(
    buf: SculptBuffer,
    shade_val: np.ndarray,
    mat_eff: np.ndarray,
    pattern_swaps: dict[int, int] | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Apply rotation-invariant 3D object-space pixel surface relief to BOTH:
      1. shade_val (6-tone pixel texture richness)
      2. perturbed_nrm (exported 3D *_normal.png reacts physically in Godot Forward+!)
      3. optional secondary material pattern swap (magma veins, harlequin checks, Nemes stripes, gold brocade)
    """
    sv = shade_val.copy()
    nrm = buf.nrm.copy()
    mat_out = mat_eff.copy()
    rel = buf.relief
    u = buf.uvw[..., 0]
    v = buf.uvw[..., 1]
    w = buf.uvw[..., 2]
    swaps = pattern_swaps or {}

    # 1. Imbricated Dragon / Sea-Serpent Scales
    m = rel == RELIEF_SCALES
    if np.any(m):
        su = u[m] * 0.34
        sv_c = v[m] * 0.32
        row_i = np.floor(su)
        fx = (sv_c + (row_i % 2.0) * 0.5) % 1.0 - 0.5
        fy = (su % 1.0) - 0.5
        d2 = fx * fx * 1.45 + fy * fy * 1.35
        # Bright convex scale belly, dark overlapping scale crescent lip
        lip = d2 > 0.32
        sv[m] = np.clip(sv[m] + np.where(lip, -0.22, 0.14 - d2 * 0.32), 0.0, 1.0)
        nrm[m, 0] += fx * 0.38
        nrm[m, 1] += fy * 0.38

    # 2. Gnarled Longitudinal Wood-Bark Fissures & Knots
    m = rel == RELIEF_BARK
    if np.any(m):
        uu, vv = u[m], v[m]
        warp = np.sin(uu * 0.24) * 1.55 + np.cos(vv * 0.28 + uu * 0.12) * 0.85
        furrow = np.sin(vv * 1.15 + warp)
        crack = np.sin(vv * 2.6 - warp * 0.6 + uu * 0.18)
        delta = np.where(furrow < -0.58, -0.25, np.where(furrow > 0.48, 0.14, crack * 0.08))
        sv[m] = np.clip(sv[m] + delta, 0.0, 1.0)
        nrm[m, 0] += np.cos(vv * 1.15 + warp) * 0.32

    # 3. Craggy Voronoi Volcanic Basalt Plates + Glowing Magma Cracks
    m = rel == RELIEF_VORONOI_BASALT
    if np.any(m):
        uu, vv, ww = u[m] * 0.22, v[m] * 0.22, w[m] * 0.22
        # Deterministic trigonometric cellular rock-plate ridge metric (fast vectorized 3D Voronoi proxy!)
        c1 = np.abs(np.sin(uu * 1.7 + np.cos(vv * 1.3)) + np.cos(vv * 1.9 - np.sin(ww * 1.5)))
        c2 = np.abs(np.sin(vv * 2.1 + ww * 1.4) + np.cos(uu * 1.5 - ww * 1.8))
        fissure = np.minimum(c1, c2)
        deep_crack = fissure < 0.19
        bevel = (fissure >= 0.19) & (fissure < 0.42)
        sv[m] = np.clip(sv[m] + np.where(deep_crack, -0.28, np.where(bevel, -0.10, 0.11)), 0.0, 1.0)
        nrm[m, 0] += np.where(bevel, 0.28, 0.0) * np.sign(np.cos(uu * 1.7))
        nrm[m, 1] += np.where(bevel, 0.24, 0.0) * np.sign(np.sin(vv * 1.9))
        if RELIEF_VORONOI_BASALT in swaps:
            magma_mask = np.zeros_like(m)
            magma_mask[m] = fissure < 0.14
            mat_out[magma_mask] = swaps[RELIEF_VORONOI_BASALT]

    # 4. Sleek Segmented Insectoid Chitin Tergites
    m = rel == RELIEF_CHITIN
    if np.any(m):
        uu = u[m] * 0.38
        band = np.sin(uu * math.pi)
        seam = np.abs(band) < 0.18
        sv[m] = np.clip(sv[m] + np.where(seam, -0.22, 0.11 * np.sign(band)), 0.0, 1.0)
        nrm[m, 1] += np.cos(uu * math.pi) * 0.28
        if RELIEF_CHITIN in swaps:
            stripe_m = np.zeros_like(m)
            stripe_m[m] = (np.floor(uu) % 2.0) == 1.0
            mat_out[stripe_m] = swaps[RELIEF_CHITIN]

    # 5. Gothic Fluted Plate Armor Ridges & Filigree Bevels
    m = rel == RELIEF_FLUTED_ARMOR
    if np.any(m):
        uu, vv = u[m], v[m]
        flute = np.cos(vv * 1.05)
        seam_u = np.abs(np.sin(uu * 0.34)) < 0.11
        sv[m] = np.clip(sv[m] + np.where(seam_u, -0.17, flute * 0.11), 0.0, 1.0)
        nrm[m, 0] += np.sin(vv * 1.05) * 0.24

    # 6. Clinker Wooden Ship Hull Planking Strakes & Rivets
    m = rel == RELIEF_WOOD_PLANKS
    if np.any(m):
        uu, vv = u[m], v[m]
        plank_v = (vv * 0.32) % 1.0
        plank_id = np.floor(vv * 0.32)
        butt_u = ((uu * 0.14 + (plank_id % 2.0) * 0.5) % 1.0) < 0.08
        seam = (plank_v < 0.14) | butt_u
        grain = np.sin(uu * 1.4 + plank_id * 2.1) * 0.06
        sv[m] = np.clip(sv[m] + np.where(seam, -0.24, grain + (plank_v - 0.5) * 0.14), 0.0, 1.0)
        nrm[m, 1] += np.where(seam, -0.35, 0.18)

    # 7. 3D-Locked Harlequin Diamond Check Pattern (E2 Pierrot!)
    m = rel == RELIEF_HARLEQUIN
    if np.any(m):
        uu, vv = u[m] * 0.24, v[m] * 0.24
        diag_a = np.floor(uu + vv)
        diag_b = np.floor(uu - vv)
        alt = ((diag_a + diag_b) % 2.0) == 0.0
        edge = (np.abs((uu + vv) % 1.0 - 0.5) > 0.44) | (np.abs((uu - vv) % 1.0 - 0.5) > 0.44)
        sv[m] = np.clip(sv[m] + np.where(edge, -0.14, np.where(alt, 0.07, -0.05)), 0.0, 1.0)
        if RELIEF_HARLEQUIN in swaps:
            sw_m = np.zeros_like(m)
            sw_m[m] = alt
            mat_out[sw_m] = swaps[RELIEF_HARLEQUIN]

    # 8. Pharaoh Striped Nemes Headcloth Folds (E4 Aurea!)
    m = rel == RELIEF_NEMES_STRIPES
    if np.any(m):
        uu = u[m] * 0.55
        stripe = (np.floor(uu) % 2.0) == 0.0
        groove = np.abs((uu % 1.0) - 0.5) > 0.42
        sv[m] = np.clip(sv[m] + np.where(groove, -0.18, 0.08), 0.0, 1.0)
        nrm[m, 1] += np.sin(uu * math.tau) * 0.22
        if RELIEF_NEMES_STRIPES in swaps:
            sw_m = np.zeros_like(m)
            sw_m[m] = stripe
            mat_out[sw_m] = swaps[RELIEF_NEMES_STRIPES]

    # 9. Translucent Glossy Royal Gel Caustic & Bubbles (S1 Gelora!)
    m = rel == RELIEF_GEL_CAUSTIC
    if np.any(m):
        uu, vv, ww = u[m], v[m], w[m]
        # Rim Fresnel translucency glow + tiny suspended spherical gel bubbles
        nz = nrm[m, 2]
        rim = np.clip(1.0 - nz, 0.0, 1.0) ** 2.0
        bub = np.sin(uu * 0.95) * np.cos(vv * 0.95) * np.sin(ww * 0.95)
        is_bub = bub > 0.72
        sv[m] = np.clip(sv[m] + rim * 0.26 + np.where(is_bub, 0.28, 0.0), 0.0, 1.0)

    # 10. Angled Feather Vane Barbules along Rachis
    m = rel == RELIEF_FEATHER_BARBS
    if np.any(m):
        uu, vv = u[m], v[m]
        barb = np.sin((uu * 0.95 - np.abs(vv) * 1.35) * 2.4)
        quill = np.abs(vv) < 0.42
        sv[m] = np.clip(sv[m] + np.where(quill, 0.14, barb * 0.11), 0.0, 1.0)
        nrm[m, 0] += barb * 0.18

    # 11. Organic Striations / Sclera Veins / Skeletal Grain
    m = rel == RELIEF_BONE_VEIN
    if np.any(m):
        uu, vv = u[m], v[m]
        vein = np.sin(vv * 1.45 + np.sin(uu * 0.42) * 1.8)
        is_v = np.abs(vein) < 0.14
        sv[m] = np.clip(sv[m] + np.where(is_v, -0.20, 0.06), 0.0, 1.0)
        nrm[m, 0] += np.cos(vv * 1.45) * 0.18

    # 12. Embroidered Liturgical / Royal Cloth Brocade
    m = rel == RELIEF_BROCADE
    if np.any(m):
        uu, vv = u[m], v[m]
        scroll = np.sin(uu * 0.85) * np.cos(vv * 0.85)
        hem_band = (vv > 21.0) & (vv < 25.5)
        sv[m] = np.clip(sv[m] + np.where(hem_band, 0.16, scroll * 0.09), 0.0, 1.0)
        if RELIEF_BROCADE in swaps:
            sw_m = np.zeros_like(m)
            sw_m[m] = hem_band & (scroll > -0.15)
            mat_out[sw_m] = swaps[RELIEF_BROCADE]

    # Renormalize perturbed normals safely
    nrm[..., 2] = np.maximum(0.08, nrm[..., 2])
    nrm = _normalize(nrm)
    return sv, nrm, mat_out


def shade_sculpt_buffer(
    buf: SculptBuffer,
    ramps: dict[int, list[tuple[int, int, int]]],
    emissive_mats: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]] | None = None,
    spec_mat_ids: set[int] | None = None,
    skin_mat_ids: set[int] | None = None,
    outline_ink: tuple[int, int, int] = (16, 11, 24),
    pattern_swaps: dict[int, int] | None = None,
    post_paint_fn=None,
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """
    High-speed 100% vectorized HD-2D pixel-PBR shading pass for SculptBuffer:
      - Part-aware 3D crease & overhang AO (seamless on shared-part organic bodies, crisp on overlapping armor/feathers)
      - 3D Object-Space surface relief perturbing BOTH 6-tone albedo & exported 3D normal map!
      - Selective HDR emissive masks (zero white washout)
      - Vectorized 1px dark hue-shifted selective outline strictly around non-emissive body pixels
    """
    h, w = buf.h, buf.w
    occ = buf.mat > 0
    emi_set = set(emissive_mats.keys()) if emissive_mats else set()
    spec_set = spec_mat_ids or set()
    skin_set = skin_mat_ids or set()

    is_emi_init = np.zeros((h, w), dtype=bool)
    for em_id in emi_set:
        is_emi_init |= (buf.mat == em_id)

    crease_ao = np.zeros((h, w), dtype=np.float32)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        z_nb = np.roll(np.roll(buf.z, dy, axis=0), dx, axis=1)
        p_nb = np.roll(np.roll(buf.part, dy, axis=0), dx, axis=1)
        m_nb = np.roll(np.roll(buf.mat, dy, axis=0), dx, axis=1)
        emi_nb = np.roll(np.roll(is_emi_init, dy, axis=0), dx, axis=1)
        valid_nb = (m_nb > 0) & (~emi_nb)
        overlapped = occ & valid_nb & (p_nb != buf.part) & ((z_nb - buf.z) > 0.75)
        crease_ao = np.where(overlapped, np.maximum(crease_ao, 0.34), crease_ao)

    z_up = np.roll(buf.z, 1, axis=0)
    p_up = np.roll(buf.part, 1, axis=0)
    m_up = np.roll(buf.mat, 1, axis=0)
    emi_up = np.roll(is_emi_init, 1, axis=0)
    under_hang = occ & (m_up > 0) & (~emi_up) & (p_up != buf.part) & ((z_up - buf.z) > 0.50)
    crease_ao = np.where(under_hang, np.maximum(crease_ao, 0.44), crease_ao)

    key_dir = np.array([-0.48, 0.58, 0.66], dtype=np.float32)
    key_dir /= np.linalg.norm(key_dir)
    half_dir = key_dir + np.array([0.0, 0.0, 1.0], dtype=np.float32)
    half_dir /= np.linalg.norm(half_dir)

    ndl = buf.nrm[..., 0] * key_dir[0] + buf.nrm[..., 1] * key_dir[1] + buf.nrm[..., 2] * key_dir[2]
    shade_val = np.clip(ndl * 0.62 + 0.45 - crease_ao, 0.0, 1.0)

    # Apply 3D object-space relief to shade_val, normals, and optional patterned materials!
    shade_val, pert_nrm, mat_eff = _eval_3d_relief(buf, shade_val, buf.mat, pattern_swaps=pattern_swaps)
    ndh = pert_nrm[..., 0] * half_dir[0] + pert_nrm[..., 1] * half_dir[1] + pert_nrm[..., 2] * half_dir[2]

    is_emi_px = np.zeros((h, w), dtype=bool)
    for em_id in emi_set:
        is_emi_px |= (mat_eff == em_id)

    albedo = np.zeros((h, w, 4), dtype=np.uint8)
    emissive = np.zeros((h, w, 4), dtype=np.uint8)

    for mat_id, ramp in ramps.items():
        mask = mat_eff == mat_id
        if not np.any(mask):
            continue
        sv = shade_val[mask]
        band = np.zeros(sv.shape, dtype=np.int32)
        band = np.where(sv >= 0.25, 1, band)
        band = np.where(sv >= 0.48, 2, band)
        band = np.where(sv >= 0.70, 3, band)
        band = np.where(sv >= 0.88, 4, band)

        if mat_id in spec_set:
            band = np.where(ndh[mask] > 0.87, 4, band)
            band = np.where(ndh[mask] > 0.94, 5, band)
        elif mat_id in skin_set:
            band = np.clip(band, 1, 3)

        ramp_arr = np.asarray(ramp, dtype=np.uint8)
        albedo[mask, :3] = ramp_arr[band]
        albedo[mask, 3] = 255

        if emissive_mats and mat_id in emissive_mats:
            core_rgb, glow_rgb = emissive_mats[mat_id]
            nz_w = pert_nrm[mask, 2]
            is_core = nz_w > 0.50
            core_c = np.asarray(core_rgb, dtype=np.uint8)
            glow_c = np.asarray(glow_rgb, dtype=np.uint8)
            col_e = np.where(is_core[:, None], core_c[None, :], glow_c[None, :])
            albedo[mask, :3] = col_e
            emissive[mask, :3] = col_e
            emissive[mask, 3] = 255

    if post_paint_fn is not None:
        post_paint_fn(albedo, emissive, buf)

    # 100% Vectorized 1px selective dark outline strictly around non-emissive body pixels!
    solid_non_emi = (albedo[..., 3] > 200) & (~is_emi_px) & (emissive[..., 3] < 40)
    empty = albedo[..., 3] == 0
    sr = np.zeros((h, w), dtype=np.int32)
    sg = np.zeros((h, w), dtype=np.int32)
    sb = np.zeros((h, w), dtype=np.int32)
    cnt = np.zeros((h, w), dtype=np.int32)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nb_m = np.roll(np.roll(solid_non_emi, dy, axis=0), dx, axis=1)
        nb_a = np.roll(np.roll(albedo, dy, axis=0), dx, axis=1)
        sr += np.where(nb_m, nb_a[..., 0].astype(np.int32), 0)
        sg += np.where(nb_m, nb_a[..., 1].astype(np.int32), 0)
        sb += np.where(nb_m, nb_a[..., 2].astype(np.int32), 0)
        cnt += nb_m.astype(np.int32)

    out_mask = empty & (cnt > 0)
    out_mask[0, :] = False
    out_mask[-1, :] = False
    out_mask[:, 0] = False
    out_mask[:, -1] = False

    if np.any(out_mask):
        c_div = np.maximum(1, cnt[out_mask])
        ar = sr[out_mask] // c_div
        ag = sg[out_mask] // c_div
        ab = sb[out_mask] // c_div
        albedo[out_mask, 0] = np.clip((ar * 22 + outline_ink[0] * 78) // 100, 8, 60).astype(np.uint8)
        albedo[out_mask, 1] = np.clip((ag * 22 + outline_ink[1] * 78) // 100, 6, 52).astype(np.uint8)
        albedo[out_mask, 2] = np.clip((ab * 22 + outline_ink[2] * 78) // 100, 12, 68).astype(np.uint8)
        albedo[out_mask, 3] = 255

    # Camera-space 3D Normal Map export (+X right, +Y up, +Z toward viewer)
    nrm_rgba = np.zeros((h, w, 4), dtype=np.uint8)
    nrm_rgba[..., 0] = 128
    nrm_rgba[..., 1] = 128
    nrm_rgba[..., 2] = 255
    has_px = albedo[..., 3] > 0
    nrm_rgba[has_px, 3] = 255
    body_px = occ & has_px
    nrm_rgba[body_px, 0] = np.clip(np.round((pert_nrm[body_px, 0] * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    nrm_rgba[body_px, 1] = np.clip(np.round((pert_nrm[body_px, 1] * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    nrm_rgba[body_px, 2] = np.clip(np.round((np.maximum(0.05, pert_nrm[body_px, 2]) * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)

    return (
        Image.fromarray(albedo, mode="RGBA"),
        Image.fromarray(nrm_rgba, mode="RGBA"),
        Image.fromarray(emissive, mode="RGBA"),
    )


# ------------------------------------------------------------------
# PIXEL-ART FACIAL / DETAIL POST-PAINT HELPERS
# ------------------------------------------------------------------

def project_to_px(buf: SculptBuffer, pt3: tuple[float, float, float]) -> tuple[int, int, float]:
    """Project a character-space 3D point to integer pixel (x, y) and camera z."""
    c = buf.to_cam(pt3)
    px = int(round(float(c[0]) + buf.cx_col))
    py = int(round(buf.h - 1 - buf.foot_row_from_bottom - float(c[1])))
    return px, py, float(c[2])


def paint_glow_eye(
    albedo: np.ndarray,
    emissive: np.ndarray,
    buf: SculptBuffer,
    pt3: tuple[float, float, float],
    core_rgb: tuple[int, int, int],
    glow_rgb: tuple[int, int, int],
    w_px: int = 2,
    h_px: int = 1,
    slit_rgb: tuple[int, int, int] | None = None,
    face_fwd_min_z: float = 0.08,
    head_rot: np.ndarray | None = None,
) -> None:
    """Paint crisp camera-facing glowing pixel eye strictly when head faces camera."""
    fwd = np.array([0.0, 0.0, 1.0], dtype=np.float32)
    if head_rot is not None:
        fwd = head_rot @ fwd
    fwd_cam = buf.to_cam(fwd)
    if float(fwd_cam[2]) < face_fwd_min_z:
        return
    px, py, pz = project_to_px(buf, pt3)
    h, w = buf.h, buf.w
    for dy in range(-h_px, h_px + 1):
        for dx in range(-w_px, w_px + 1):
            xx, yy = px + dx, py + dy
            if 0 <= xx < w and 0 <= yy < h and buf.mat[yy, xx] > 0 and pz >= buf.z[yy, xx] - 3.5:
                if slit_rgb is not None and dx == 0:
                    albedo[yy, xx] = (*slit_rgb, 255)
                    emissive[yy, xx] = (0, 0, 0, 0)
                elif abs(dx) <= max(0, w_px - 1) and dy == 0:
                    albedo[yy, xx] = (*core_rgb, 255)
                    emissive[yy, xx] = (*core_rgb, 255)
                elif abs(dx) + abs(dy) <= w_px + h_px - 1:
                    albedo[yy, xx] = (*glow_rgb, 255)
                    emissive[yy, xx] = (*glow_rgb, 255)
