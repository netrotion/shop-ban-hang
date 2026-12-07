"""Antigravity Live Bridge Daemon (Studio Edition — Gemini 4 Carbon High) for Aetherfall: Terraria 3D2D.

Capabilities:
  - Defaults to the strongest model & highest thinking effort (`gemini-4-carbon-high`, fallback `pro`).
  - Streams REAL-TIME thinking snippets, active tool calls, verified model ID, token usage & elapsed time
    from `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` into
    `live_bridge/agent_stream.json` so the running Godot game shows live Agent progress!
  - Preserves multi-turn conversational context (`live_bridge/session_history.json`) and supports
    live 3D viewport screenshot inspection (`live_bridge/latest_viewport.png`) + full engine/debug telemetry!
  - Creates automatic pre-edit file checkpoints (`live_bridge/checkpoints/ckpt_*` + diff line stats),
    supports 1-click Rollback (`action: "rollback"`) and Cancel (`cancel_signal.json`),
    and runs automatic Godot `--headless --quit` syntax verification with 1 self-healing fix pass
    (auto-restoring backup if unfixable so the running game NEVER crashes!).
  - SECURITY: Strictly reads `ANTIGRAVITY_LS_ADDRESS`, `ANTIGRAVITY_CSRF_TOKEN`, `ANTIGRAVITY_PROJECT_ID`
    from in-memory `os.environ` — NEVER persists credentials or tokens to disk.
"""
from __future__ import annotations

import difflib
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
BRIDGE_DIR = ROOT / "live_bridge"
INBOX_FILE = BRIDGE_DIR / "inbox_prompt.json"
OUTBOX_FILE = BRIDGE_DIR / "outbox_reply.json"
STREAM_FILE = BRIDGE_DIR / "agent_stream.json"
AGENT_REPLY_FILE = BRIDGE_DIR / "agent_reply.txt"
LIVE_COMMANDS_FILE = BRIDGE_DIR / "live_commands.json"
AGENT_COMMANDS_FILE = BRIDGE_DIR / "agent_commands.json"
STATUS_FILE = BRIDGE_DIR / "daemon_status.json"
CANCEL_FILE = BRIDGE_DIR / "cancel_signal.json"
SESSION_FILE = BRIDGE_DIR / "session_history.json"
CKPT_DIR = BRIDGE_DIR / "checkpoints"
CKPT_INDEX_FILE = BRIDGE_DIR / "checkpoints_index.json"
PID_FILE = BRIDGE_DIR / "daemon.pid"

BRAIN_ROOT = Path.home() / ".gemini" / "antigravity" / "brain"
GODOT_CONSOLE = Path(r"D:\LEVIETHUNG\SOURCE CODE\sandboxes\tools\godot4\Godot_v4.4.1-stable_win64_console.exe")

DEFAULT_MODEL = "gemini-4-carbon-high"
MODEL_LABELS: dict[str, str] = {
    "gemini-4-carbon-high": "Gemini 4 Carbon (High)",
    "pro": "Gemini Pro (High)",
    "flash": "Gemini Flash (Fast)",
}
TRACKED_EXTS = {".gd", ".gdshader", ".tscn", ".png", ".wav", ".py", ".md", ".canvas"}
TEXT_BACKUP_EXTS = {".gd", ".gdshader", ".tscn", ".godot", ".md", ".canvas"}
KG_SNAPSHOT_FILE = ROOT / "vault" / ".kg_cache" / "graph_snapshot.json"


def _atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def _read_json_safe(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return default


def _snapshot_project_mtimes() -> dict[str, float]:
    snap: dict[str, float] = {}
    for folder in ("scripts", "shaders", "scenes", "assets", "vault"):
        base = ROOT / folder
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if ".kg_cache" in p.parts or ".obsidian" in p.parts:
                continue
            if p.is_file() and p.suffix.lower() in TRACKED_EXTS:
                snap[p.relative_to(ROOT).as_posix()] = p.stat().st_mtime
    pg = ROOT / "project.godot"
    if pg.exists():
        snap["project.godot"] = pg.stat().st_mtime
    return snap


def _snapshot_code_contents() -> dict[str, bytes]:
    snap: dict[str, bytes] = {}
    for folder in ("scripts", "shaders", "scenes", "vault"):
        base = ROOT / folder
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if ".kg_cache" in p.parts or ".obsidian" in p.parts:
                continue
            if p.is_file() and p.suffix.lower() in TEXT_BACKUP_EXTS:
                try:
                    snap[p.relative_to(ROOT).as_posix()] = p.read_bytes()
                except Exception:
                    pass
    pg = ROOT / "project.godot"
    if pg.exists():
        snap["project.godot"] = pg.read_bytes()
    return snap


def _build_kg_digest() -> str:
    snap = _read_json_safe(KG_SNAPSHOT_FILE, {})
    if not isinstance(snap, dict) or not snap.get("summary"):
        return "Obsidian Gameplay Knowledge Graph: `vault/` (chạy `D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py status`)."
    sm = snap["summary"]
    counts = sm.get("counts_by_type", {})
    return (
        f"Obsidian Gameplay Knowledge Graph (`{ROOT / 'vault'}` | MCP `terraria3d-kg`): "
        f"{sm.get('total_nodes', 0)} nodes, {sm.get('total_edges', 0)} edges "
        f"(items={counts.get('item', 0)}, recipes={counts.get('recipe', 0)}, heroes={counts.get('hero', 0)}, "
        f"mobs={counts.get('mob', 0)}, boss={counts.get('boss', 0)}, vfx={counts.get('vfx', 0)}), "
        f"broken_links={sm.get('broken_links_count', 0)}, in_sync={sm.get('in_sync', True)}."
    )


def _restore_code_contents(backup: dict[str, bytes], changed_files: list[str]) -> list[str]:
    restored: list[str] = []
    for rel in changed_files:
        target = ROOT / rel
        if rel in backup:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(backup[rel])
            restored.append(rel)
        elif target.exists() and target.suffix.lower() in TEXT_BACKUP_EXTS:
            # Remove newly created broken script
            try:
                target.unlink()
                restored.append(rel)
            except Exception:
                pass
    return restored


def _diff_mtimes(before: dict[str, float], after: dict[str, float]) -> list[str]:
    changed: list[str] = []
    for rel, mt in after.items():
        if rel not in before or mt > before[rel] + 0.001:
            changed.append(rel)
    return sorted(changed)


def _compute_file_diffs(before_bytes: dict[str, bytes], changed_files: list[str]) -> list[dict[str, Any]]:
    summaries: list[dict[str, Any]] = []
    for rel in changed_files:
        p = ROOT / rel
        if p.suffix.lower() not in TEXT_BACKUP_EXTS or not p.exists():
            summaries.append({"file": rel, "added": 0, "removed": 0, "binary": True})
            continue
        old_txt = before_bytes.get(rel, b"").decode("utf-8", errors="replace").splitlines()
        new_txt = p.read_text(encoding="utf-8", errors="replace").splitlines()
        added = 0
        removed = 0
        for ln in difflib.unified_diff(old_txt, new_txt, lineterm=""):
            if ln.startswith("+") and not ln.startswith("+++"):
                added += 1
            elif ln.startswith("-") and not ln.startswith("---"):
                removed += 1
        summaries.append({"file": rel, "added": added, "removed": removed, "binary": False})
    return summaries


def _save_checkpoint(
    before_bytes: dict[str, bytes],
    changed_files: list[str],
    prompt: str,
    model_used: str,
    duration_s: float,
    diff_stats: list[dict[str, Any]],
) -> str:
    CKPT_DIR.mkdir(parents=True, exist_ok=True)
    ckpt_id = f"ckpt_{int(time.time())}"
    folder = CKPT_DIR / ckpt_id
    folder.mkdir(parents=True, exist_ok=True)

    manifest_files: list[dict[str, Any]] = []
    for rel in changed_files:
        if rel in before_bytes:
            dst = folder / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(before_bytes[rel])
            manifest_files.append({"rel": rel, "existed_before": True})
        else:
            manifest_files.append({"rel": rel, "existed_before": False})

    entry = {
        "id": ckpt_id,
        "time_label": datetime.now().strftime("%H:%M:%S"),
        "timestamp": time.time(),
        "prompt": prompt[:120],
        "model": model_used,
        "duration_s": round(duration_s, 1),
        "files": manifest_files,
        "diffs": diff_stats,
    }
    _atomic_write_json(folder / "manifest.json", entry)

    index: list[dict[str, Any]] = _read_json_safe(CKPT_INDEX_FILE, [])
    if not isinstance(index, list):
        index = []
    index.insert(0, entry)
    # Keep latest 8 checkpoints on disk
    while len(index) > 8:
        old = index.pop()
        old_dir = CKPT_DIR / str(old.get("id", ""))
        if old_dir.exists():
            shutil.rmtree(old_dir, ignore_errors=True)
    _atomic_write_json(CKPT_INDEX_FILE, index)
    return ckpt_id


def _api_call(endpoint: str, payload: dict[str, Any], timeout: float = 25.0) -> dict[str, Any]:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    token = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    if not addr or not token:
        raise RuntimeError("Thiếu biến môi trường ANTIGRAVITY_LS_ADDRESS / ANTIGRAVITY_CSRF_TOKEN.")
    url = f"http://{addr}/product.v1.ConversationService/{endpoint}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": token,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _check_ls_connected() -> bool:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    token = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    conv_id = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "").strip()
    if not addr or not token:
        return False
    try:
        if conv_id:
            _api_call("GetConversation", {"conversationId": conv_id}, timeout=4.0)
        else:
            _api_call("ListConversations", {"pageSize": 1}, timeout=4.0)
        return True
    except Exception:
        return False


def _verify_godot_syntax() -> tuple[bool, str]:
    if not GODOT_CONSOLE.exists():
        return True, ""
    try:
        proc = subprocess.run(
            [str(GODOT_CONSOLE), "--path", str(ROOT), "--headless", "--quit"],
            capture_output=True,
            text=True,
            timeout=28,
            encoding="utf-8",
            errors="replace",
        )
        combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
        err_lines = [
            ln.strip()
            for ln in combined.splitlines()
            if ("SCRIPT ERROR" in ln or "Parse Error" in ln or "ERROR:" in ln)
            and "Vulkan" not in ln
            and "headless" not in ln.lower()
        ]
        if proc.returncode != 0 or err_lines:
            return False, " | ".join(err_lines[:4]) or f"Godot exit={proc.returncode}"
        return True, ""
    except Exception as exc:
        return False, str(exc)


def _parse_transcript_progress(child_id: str) -> dict[str, Any]:
    """Reads Antigravity's live transcript.jsonl for real-time thinking, tool calls, model ID & final reply."""
    t_path = BRAIN_ROOT / child_id / ".system_generated" / "logs" / "transcript.jsonl"
    info: dict[str, Any] = {
        "actual_model": "",
        "step_count": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "latest_thinking": "",
        "recent_tools": [],
        "final_content": "",
    }
    if not t_path.exists():
        return info
    try:
        lines = t_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return info

    tools_acc: list[str] = []
    for raw_ln in lines:
        raw_ln = raw_ln.strip()
        if not raw_ln:
            continue
        try:
            obj = json.loads(raw_ln)
        except Exception:
            continue
        info["step_count"] += 1
        if obj.get("model"):
            info["actual_model"] = str(obj["model"])
        if obj.get("input_tokens"):
            info["input_tokens"] = int(obj.get("input_tokens", 0))
        if obj.get("output_tokens"):
            info["output_tokens"] += int(obj.get("output_tokens", 0))
        if obj.get("thinking"):
            th = " ".join(str(obj["thinking"]).split())
            if th:
                if len(th) > 220:
                    tail = th[-220:]
                    sp = tail.find(" ")
                    info["latest_thinking"] = ("…" + tail[sp + 1:]) if sp > 0 else ("…" + tail)
                else:
                    info["latest_thinking"] = th
        if obj.get("tool_calls") and isinstance(obj["tool_calls"], list):
            for tc in obj["tool_calls"]:
                if not isinstance(tc, dict):
                    continue
                tname = str(tc.get("name", ""))
                args = tc.get("args", {})
                detail = ""
                if isinstance(args, dict):
                    for key in ("Path", "focus", "toolSummary", "CommandLine"):
                        if key in args and args[key]:
                            val = str(args[key]).strip('"').replace("\\\\", "\\")
                            if key == "Path":
                                val = Path(val).name
                            detail = val[:44]
                            break
                tools_acc.append(f"{tname}({detail})" if detail else tname)
        if obj.get("source") == "MODEL" and obj.get("content"):
            c_txt = str(obj["content"]).strip()
            if c_txt:
                info["final_content"] = c_txt

    info["recent_tools"] = tools_acc[-5:]
    return info


def _create_conversation_with_fallback(payload: dict[str, Any]) -> tuple[str, str]:
    requested_model = str(payload.get("model", DEFAULT_MODEL)) or DEFAULT_MODEL
    payload["model"] = requested_model
    try:
        created = _api_call("CreateConversation", payload, timeout=25.0)
        conv_obj = created.get("conversation", created) if isinstance(created, dict) else {}
        cid = str((conv_obj.get("id", "") if isinstance(conv_obj, dict) else "") or created.get("conversationId", "") or created.get("id", ""))
        if cid:
            return cid, requested_model
    except urllib.error.HTTPError as exc:
        if requested_model != "pro":
            print(f"[AntigravityLiveDaemon] Model '{requested_model}' HTTP {exc.code}, falling back to 'pro'", flush=True)
            payload["model"] = "pro"
            created = _api_call("CreateConversation", payload, timeout=25.0)
            conv_obj = created.get("conversation", created) if isinstance(created, dict) else {}
            cid = str((conv_obj.get("id", "") if isinstance(conv_obj, dict) else "") or created.get("conversationId", "") or created.get("id", ""))
            if cid:
                return cid, "pro"
        raise
    raise RuntimeError("CreateConversation không trả conversation id.")


def _run_agent_turn(
    req_id: str,
    model_name: str,
    agent_brief: str,
    before_snap: dict[str, float],
    phase_label: str = "Carbon-High",
) -> tuple[str, dict[str, Any], bool]:
    """Spawns an Antigravity conversation, streams live transcript.jsonl telemetry, returns (final_state, t_info, cancelled)."""
    project_id = os.environ.get("ANTIGRAVITY_PROJECT_ID", "").strip()
    payload: dict[str, Any] = {
        "prompt": [{"text": agent_brief}],
        "model": model_name,
        "tags": ["terraria3d-ingame-tab", "carbon-high-studio"],
    }
    if project_id:
        payload["projectId"] = project_id

    child_id, resolved_model = _create_conversation_with_fallback(payload)
    t_start = time.time()
    deadline = t_start + 420.0
    final_state = "RUN_STATE_RUNNING"
    t_info: dict[str, Any] = {}
    cancelled = False

    while time.time() < deadline:
        if CANCEL_FILE.exists():
            try:
                CANCEL_FILE.unlink()
            except Exception:
                pass
            cancelled = True
            break

        time.sleep(0.85)
        st_resp = _api_call("GetConversation", {"conversationId": child_id}, timeout=12.0)
        conv_data = st_resp.get("conversation", st_resp) if isinstance(st_resp, dict) else {}
        state_obj = conv_data.get("state", {}) if isinstance(conv_data, dict) else {}
        final_state = str((state_obj.get("runState", "") if isinstance(state_obj, dict) else "") or st_resp.get("runState", ""))

        t_info = _parse_transcript_progress(child_id)
        live_changed = _diff_mtimes(before_snap, _snapshot_project_mtimes())
        elapsed = round(time.time() - t_start, 1)
        now_t = time.time()
        _write_heartbeat(True, active_model=t_info.get("actual_model") or resolved_model, now=now_t)

        _atomic_write_json(
            STREAM_FILE,
            {
                "request_id": req_id,
                "active": final_state == "RUN_STATE_RUNNING",
                "conversation_id": child_id,
                "phase": phase_label,
                "requested_model": resolved_model,
                "actual_model": t_info.get("actual_model") or resolved_model,
                "elapsed_sec": elapsed,
                "step_count": t_info.get("step_count", 0),
                "input_tokens": t_info.get("input_tokens", 0),
                "output_tokens": t_info.get("output_tokens", 0),
                "latest_thinking": t_info.get("latest_thinking", ""),
                "recent_tools": t_info.get("recent_tools", []),
                "modified_so_far": live_changed[:8],
                "updated_at": now_t,
            },
        )

        if final_state in ("RUN_STATE_IDLE", "RUN_STATE_ERROR", "RUN_STATE_CANCELLED"):
            break

    # Final transcript snapshot after loop ends
    t_info = _parse_transcript_progress(child_id)
    _atomic_write_json(
        STREAM_FILE,
        {
            "request_id": req_id,
            "active": False,
            "conversation_id": child_id,
            "phase": phase_label,
            "requested_model": resolved_model,
            "actual_model": t_info.get("actual_model") or resolved_model,
            "elapsed_sec": round(time.time() - t_start, 1),
            "step_count": t_info.get("step_count", 0),
            "input_tokens": t_info.get("input_tokens", 0),
            "output_tokens": t_info.get("output_tokens", 0),
            "latest_thinking": t_info.get("latest_thinking", ""),
            "recent_tools": t_info.get("recent_tools", []),
            "modified_so_far": _diff_mtimes(before_snap, _snapshot_project_mtimes())[:8],
            "updated_at": time.time(),
        },
    )
    return final_state, t_info, cancelled


def _append_session_turn(prompt: str, reply: str, modified: list[str], model_used: str) -> None:
    hist: list[dict[str, Any]] = _read_json_safe(SESSION_FILE, [])
    if not isinstance(hist, list):
        hist = []
    hist.append(
        {
            "time": datetime.now().strftime("%H:%M:%S"),
            "prompt": prompt[:240],
            "reply": reply[:360],
            "modified_files": modified[:8],
            "model": model_used,
        }
    )
    hist = hist[-8:]
    _atomic_write_json(SESSION_FILE, hist)


def _format_session_memory() -> str:
    hist = _read_json_safe(SESSION_FILE, [])
    if not isinstance(hist, list) or not hist:
        return "(Chưa có lịch sử trước đó)"
    lines = []
    for h in hist[-5:]:
        f_tag = f" [Sửa: {', '.join(Path(x).name for x in h.get('modified_files', []))}]" if h.get("modified_files") else ""
        lines.append(f"- [{h.get('time', '')}] Người chơi: {h.get('prompt', '')} -> Agent{f_tag}: {h.get('reply', '')[:160]}")
    return "\n".join(lines)


def _handle_rollback(req: dict[str, Any]) -> None:
    req_id = str(req.get("request_id", ""))
    target_id = str(req.get("checkpoint_id", "")).strip()
    index: list[dict[str, Any]] = _read_json_safe(CKPT_INDEX_FILE, [])
    if not isinstance(index, list) or not index:
        _atomic_write_json(
            OUTBOX_FILE,
            {
                "request_id": req_id,
                "status": "error",
                "reply": "Chưa có bản Checkpoint nào để hoàn tác!",
                "modified_files": [],
                "reload_scene": False,
            },
        )
        return

    chosen = index[0]
    if target_id:
        for item in index:
            if str(item.get("id", "")) == target_id:
                chosen = item
                break

    cid = str(chosen.get("id", ""))
    cdir = CKPT_DIR / cid
    restored: list[str] = []
    for finfo in chosen.get("files", []):
        rel = str(finfo.get("rel", ""))
        if not rel:
            continue
        dst = ROOT / rel
        if finfo.get("existed_before", True):
            src = cdir / rel
            if src.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                restored.append(rel)
        else:
            if dst.exists():
                dst.unlink(missing_ok=True)
                restored.append(rel)

    ok_syn, err_s = _verify_godot_syntax()
    if not ok_syn:
        _atomic_write_json(
            OUTBOX_FILE,
            {
                "request_id": req_id,
                "status": "error",
                "reply": f"Hoàn tác {cid} gặp lỗi cú pháp: {err_s}",
                "modified_files": restored,
                "reload_scene": False,
            },
        )
        return

    _atomic_write_json(
        OUTBOX_FILE,
        {
            "request_id": req_id,
            "status": "done",
            "reply": f"⏪ Đã hoàn tác thành công về Checkpoint {cid} ({chosen.get('time_label', '')}) — khôi phục {len(restored)} file! Đang Hot-Reload...",
            "modified_files": restored,
            "reload_scene": True,
        },
    )


def _handle_request(req: dict[str, Any]) -> None:
    req_id = str(req.get("request_id", ""))
    action = str(req.get("action", "prompt")).strip().lower()
    if action == "rollback":
        _handle_rollback(req)
        return

    user_prompt = str(req.get("prompt", "")).strip()
    req_model = str(req.get("model", DEFAULT_MODEL)).strip() or DEFAULT_MODEL
    ctx = req.get("context", {})
    screenshot_p = str(req.get("screenshot_path", "")).strip()
    if not req_id or not user_prompt:
        return

    if CANCEL_FILE.exists():
        CANCEL_FILE.unlink(missing_ok=True)
    if AGENT_REPLY_FILE.exists():
        AGENT_REPLY_FILE.unlink(missing_ok=True)
    if AGENT_COMMANDS_FILE.exists():
        AGENT_COMMANDS_FILE.unlink(missing_ok=True)

    model_label = MODEL_LABELS.get(req_model, req_model)
    print(f"[AntigravityLiveDaemon] Processing {req_id} on {req_model}: {user_prompt[:80]}", flush=True)

    _atomic_write_json(
        OUTBOX_FILE,
        {
            "request_id": req_id,
            "status": "working",
            "reply": f"{model_label} đang phân tích telemetry, đọc mã nguồn & xử lý yêu cầu...",
            "modified_files": [],
            "reload_scene": False,
        },
    )

    if not _check_ls_connected():
        _atomic_write_json(
            OUTBOX_FILE,
            {
                "request_id": req_id,
                "status": "error",
                "reply": "Antigravity Daemon chưa kết nối được Language Server IDE.",
                "modified_files": [],
                "reload_scene": False,
            },
        )
        return

    before_mtimes = _snapshot_project_mtimes()
    before_bytes = _snapshot_code_contents()
    t0 = time.time()

    screenshot_instr = ""
    if screenshot_p and Path(screenshot_p).exists():
        screenshot_instr = (
            f"\n- ẢNH CHỤP TRỰC TIẾP MÀN HÌNH 3D HIỆN TẠI CỦA NGƯỜI CHƠI: `{screenshot_p}` "
            "(HÃY DÙNG `read_file` XEM ẢNH NÀY ĐỂ QUAN SÁT TRỰC QUAN TRƯỚC KHI CHẨN ĐOÁN / SỬA!)"
        )

    agent_brief = (
        f"BẠN LÀ ANTIGRAVITY AGENT STUDIO ({model_label} — EFFORT CAO NHẤT) ĐANG CHAT, DEBUG & CẬP NHẬT TRỰC TIẾP GAME GODOT 4.4 ĐANG CHẠY!\n"
        f"- Workspace: {ROOT}\n"
        f"- Kho Tri Thức Obsidian (SSOT): {_build_kg_digest()}\n"
        f"- Telemetry & Trạng thái game trực tiếp:\n{json.dumps(ctx, ensure_ascii=False, indent=2)}"
        f"{screenshot_instr}\n"
        f"- Lịch sử tương tác gần đây trong phiên:\n{_format_session_memory()}\n\n"
        f"=== YÊU CẦU TRỰC TIẾP TỪ NGƯỜI CHƠI ===\n{user_prompt}\n\n"
        "QUY TẮC BẮT BUỘC:\n"
        "1. Nếu người chơi hỏi/chẩn đoán/debug/thảo luận: phân tích sâu, chính xác, trả lời ngắn gọn dễ đọc bằng tiếng Việt (không cần sửa file nếu chỉ hỏi).\n"
        f"1b. CHẠY LỆNH TRỰC TIẾP TRONG GAME ĐANG CHẠY (KHÔNG CẦN RELOAD SCENE): Nếu người chơi yêu cầu triệu hồi Boss/quái, cấp/rớt/trang bị items, đặt công trình, đổi chỉ số, bầu trời, nhạc nền hoặc dịch chuyển ngay trong phiên chơi hiện tại, HÃY ghi mảng JSON lệnh vào `{LIVE_COMMANDS_FILE}` (chạy tức thì trong 0.2s) hoặc `{AGENT_COMMANDS_FILE}` (chạy ngay khi trả lời). Các `op` hỗ trợ: `summon_boss` (`phase`: 1|2|3), `boss_action` (`sub`: kill|pipeline, `pipeline`), `spawn_mob` (`mob`: golem|raider|slime, `count`), `smite_mobs`, `clear_mobs`, `give_item` (`item_id`, `count`, `select`), `drop_item` (`item_id`, `count`), `give_pack` (`pack`: starter|endgame|all_items|weapons|tools|armor|accessories|materials|skins), `equip_item` (`item_id`), `equip_set` (`set_id`: copper|vanguard|aether), `place_structure` (`struct_id`: workbench|furnace|torch_brazier|wall_pillar|arena, `count`), `spawn_node` (`node_kind`, `count`), `set_stat` (`stat`: heal|mana_full|god|max_hp|max_mana|speed|jump|dmg, `value`), `set_skin` (`skin_id`), `set_sky` (`preset`: day|dusk|night|bloodmoon), `set_bgm` (`track`), `set_camera` (`mode`, `zoom_pct`), `teleport` (`x`, `z`, `label`), `clear_world`.\n"
        "2. GRAPH-FIRST (BẮT BUỘC CHO MỌI CẬP NHẬT GAMEPLAY/ITEMS/RECIPES/SKILLS/MOBS): Trước khi thêm hoặc sửa gameplay, HÃY tra cứu Obsidian Knowledge Graph (dùng MCP `terraria3d-kg` hoặc chạy `D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py inspect/impact <id>`), cập nhật node `.md` + `[[wikilinks]]` trong `vault/` và chạy `D:\\Programs\\PY312\\python.exe tools/gameplay_kg_engine.py sync --write-gd` để đồng bộ `game_data.gd` & `graph_snapshot.json` (0 drift) rồi mới implement logic `.gd` / VFX tương ứng!\n"
        "3. Nếu người chơi yêu cầu sửa lỗi, cân bằng, thêm tính năng, chỉnh shader, UI, camera, AI, đồ họa: đọc file liên quan và SỬA TRỰC TIẾP mã nguồn `.gd` / `.gdshader` / `tools/bake_game_assets.py` (nếu sửa asset baker, chạy `D:\\Programs\\PY312\\python.exe tools/bake_game_assets.py`).\n"
        "4. Giữ chuẩn True 2D3D Pixel-PBR (FILTER_NEAREST, 32 texels/m, Layer 2 sprite / Layer 1 light, font tiếng Việt sắc nét) và QUY TẮC ĐA GÓC NHÌN NHÂN VẬT `vframes = 24` (8 hướng ngang × 3 dải góc dọc: Ngang chuẩn `+8.5°`, Góc nghiêng trên `+28.0°`, Góc nghiêng dưới `-16.0°` theo `.agents/rules/character-multi-pitch-angles.md`).\n"
        "5. Luôn khai báo rõ kiểu biến trong GDScript 4.4 (KHÔNG dùng `:=` với Dictionary/Array/JSON).\n"
        "6. KHÔNG làm hỏng `[Tab]` Agent Studio, `LiveAiDirector`, `LiveAiBridge`, `DebugVisualizer3D` hay `--capture-qa`.\n"
        f"7. CUỐI CÙNG, GHI tóm tắt trả lời tiếng Việt rõ ràng (2-5 câu) cho người chơi vào file: {AGENT_REPLY_FILE}"
    )

    try:
        final_state, t_info, cancelled = _run_agent_turn(req_id, req_model, agent_brief, before_mtimes, phase_label=model_label)
        if cancelled:
            changed_part = _diff_mtimes(before_mtimes, _snapshot_project_mtimes())
            if changed_part:
                ok_c, _ = _verify_godot_syntax()
                if not ok_c:
                    _restore_code_contents(before_bytes, changed_part)
            _atomic_write_json(
                OUTBOX_FILE,
                {
                    "request_id": req_id,
                    "status": "error",
                    "reply": "⏹ Đã hủy tác vụ Agent theo yêu cầu của bạn.",
                    "modified_files": [],
                    "reload_scene": False,
                },
            )
            return

        actual_model = str(t_info.get("actual_model") or req_model)
        changed = _diff_mtimes(before_mtimes, _snapshot_project_mtimes())
        agent_text = ""
        if AGENT_REPLY_FILE.exists():
            try:
                agent_text = AGENT_REPLY_FILE.read_text(encoding="utf-8", errors="replace").strip()
            except Exception:
                agent_text = ""
        if not agent_text and t_info.get("final_content"):
            agent_text = str(t_info["final_content"]).strip()

        if final_state != "RUN_STATE_IDLE":
            if changed:
                _restore_code_contents(before_bytes, changed)
            _atomic_write_json(
                OUTBOX_FILE,
                {
                    "request_id": req_id,
                    "status": "error",
                    "reply": f"Agent ({actual_model}) kết thúc với trạng thái {final_state}. Đã bảo toàn bản ổn định hiện tại.",
                    "modified_files": [],
                    "reload_scene": False,
                },
            )
            return

        agent_cmds: list[dict[str, Any]] = []
        if AGENT_COMMANDS_FILE.exists():
            parsed_c = _read_json_safe(AGENT_COMMANDS_FILE, [])
            if isinstance(parsed_c, list):
                agent_cmds = [c for c in parsed_c if isinstance(c, dict)]
            elif isinstance(parsed_c, dict) and isinstance(parsed_c.get("commands"), list):
                agent_cmds = [c for c in parsed_c["commands"] if isinstance(c, dict)]
            AGENT_COMMANDS_FILE.unlink(missing_ok=True)

        if not changed:
            reply_out = agent_text or ("Đã thực thi lệnh trực tiếp trong game!" if agent_cmds else "Agent đã hoàn tất phân tích (không thay đổi file mã nguồn).")
            _append_session_turn(user_prompt, reply_out, [], actual_model)
            _atomic_write_json(
                OUTBOX_FILE,
                {
                    "request_id": req_id,
                    "status": "done",
                    "model": actual_model,
                    "duration_s": round(time.time() - t0, 1),
                    "reply": reply_out,
                    "commands": agent_cmds,
                    "modified_files": [],
                    "diffs": [],
                    "reload_scene": False,
                },
            )
            return

        # Verify Godot 4.4 syntax; run 1 automatic self-healing Carbon-High pass if error detected!
        ok_syntax, err_msg = _verify_godot_syntax()
        if not ok_syntax:
            print(f"[AntigravityLiveDaemon] Syntax check failed ({err_msg}) -> running self-heal pass!", flush=True)
            _atomic_write_json(
                OUTBOX_FILE,
                {
                    "request_id": req_id,
                    "status": "working",
                    "reply": f"⚠ Phát hiện lỗi cú pháp Godot — {model_label} đang tự động sửa lỗi trước khi Hot-Reload...",
                    "modified_files": changed,
                    "reload_scene": False,
                },
            )
            heal_brief = (
                f"BẢN SỬA TRƯỚC GẶP LỖI CÚ PHÁP GODOT 4.4!\n"
                f"- File vừa sửa: {changed}\n"
                f"- Lỗi trình biên dịch Godot:\n{err_msg}\n\n"
                f"Hãy sửa dứt điểm lỗi cú pháp này trong workspace `{ROOT}`, đảm bảo `Godot --headless --quit` đạt exit 0, "
                f"rồi ghi ngắn gọn kết quả tiếng Việt vào `{AGENT_REPLY_FILE}`."
            )
            _, heal_info, heal_cancel = _run_agent_turn(req_id, req_model, heal_brief, before_mtimes, phase_label="Self-Heal")
            if not heal_cancel:
                changed = _diff_mtimes(before_mtimes, _snapshot_project_mtimes())
                ok_syntax, err_msg = _verify_godot_syntax()
                if heal_info.get("final_content") and not agent_text:
                    agent_text = str(heal_info["final_content"]).strip()

        if not ok_syntax:
            _restore_code_contents(before_bytes, changed)
            _atomic_write_json(
                OUTBOX_FILE,
                {
                    "request_id": req_id,
                    "status": "error",
                    "model": actual_model,
                    "reply": f"Lỗi cú pháp chưa khắc phục được ({err_msg}). Đã TỰ ĐỘNG KHÔI PHỤC bản gốc để game không crash!",
                    "modified_files": [],
                    "reload_scene": False,
                },
            )
            return

        dur_s = round(time.time() - t0, 1)
        diff_stats = _compute_file_diffs(before_bytes, changed)
        ckpt_id = _save_checkpoint(before_bytes, changed, user_prompt, actual_model, dur_s, diff_stats)
        diff_tags = ", ".join(
            f"{Path(d['file']).name}(+{d['added']}/-{d['removed']})" if not d.get("binary") else Path(d["file"]).name
            for d in diff_stats[:4]
        )
        if len(diff_stats) > 4:
            diff_tags += f" (+{len(diff_stats) - 4} file)"

        final_reply = (
            f"✓ [{actual_model} • {dur_s}s] {agent_text}\n📦 Đã cập nhật: {diff_tags} (Checkpoint: {ckpt_id})"
            if agent_text
            else f"✓ [{actual_model} • {dur_s}s] Đã sửa & kiểm tra Godot 4.4 PASS: {diff_tags} (Checkpoint: {ckpt_id})"
        )
        _append_session_turn(user_prompt, final_reply, changed, actual_model)
        _atomic_write_json(
            OUTBOX_FILE,
            {
                "request_id": req_id,
                "status": "done",
                "model": actual_model,
                "duration_s": dur_s,
                "checkpoint_id": ckpt_id,
                "reply": final_reply,
                "commands": agent_cmds,
                "modified_files": changed,
                "diffs": diff_stats,
                "reload_scene": True,
            },
        )
        print(f"[AntigravityLiveDaemon] Completed {req_id} ({actual_model}, {dur_s}s) -> {changed}", flush=True)

    except Exception as exc:
        _atomic_write_json(
            OUTBOX_FILE,
            {
                "request_id": req_id,
                "status": "error",
                "reply": f"Lỗi cầu nối Antigravity: {exc}",
                "modified_files": [],
                "reload_scene": False,
            },
        )


def _write_heartbeat(ls_ok: bool, active_model: str = DEFAULT_MODEL, now: float | None = None) -> None:
    ts = now if now is not None else time.time()
    ckpts = _read_json_safe(CKPT_INDEX_FILE, [])
    _atomic_write_json(
        STATUS_FILE,
        {
            "alive": True,
            "pid": os.getpid(),
            "ls_connected": ls_ok,
            "default_model": DEFAULT_MODEL,
            "active_model_label": MODEL_LABELS.get(active_model, active_model),
            "checkpoint_count": len(ckpts) if isinstance(ckpts, list) else 0,
            "mode": "antigravity_live" if ls_ok else "local_only",
            "updated_at": ts,
        },
    )


def main() -> None:
    BRIDGE_DIR.mkdir(parents=True, exist_ok=True)
    CKPT_DIR.mkdir(parents=True, exist_ok=True)
    PID_FILE.write_text(str(os.getpid()), encoding="utf-8")

    last_handled_id = ""
    prev = _read_json_safe(OUTBOX_FILE, {})
    if isinstance(prev, dict):
        last_handled_id = str(prev.get("request_id", ""))

    last_hb = 0.0
    ls_ok = _check_ls_connected()
    print(f"[AntigravityLiveDaemon] Studio Edition PID={os.getpid()} | model={DEFAULT_MODEL} | ls_connected={ls_ok}", flush=True)

    while True:
        now = time.time()
        if now - last_hb >= 3.0:
            ls_ok = _check_ls_connected()
            _write_heartbeat(ls_ok, DEFAULT_MODEL, now)
            last_hb = now

        if INBOX_FILE.exists():
            try:
                raw = INBOX_FILE.read_text(encoding="utf-8-sig")
                req = json.loads(raw)
                req_id = str(req.get("request_id", ""))
                if req_id and req_id != last_handled_id:
                    last_handled_id = req_id
                    _handle_request(req)
            except Exception as exc:
                print(f"[AntigravityLiveDaemon] Inbox read warning: {exc}", flush=True)

        time.sleep(0.28)


if __name__ == "__main__":
    main()
