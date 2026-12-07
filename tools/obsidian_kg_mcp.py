"""Native Model Context Protocol (MCP) Server for Aetherfall: Terraria 3D2D Obsidian Gameplay Knowledge Graph.

Uses official MCP SDK 2.x (`from mcp.server.mcpserver import MCPServer`) over stdio transport.
NEVER prints to stdout — stdout is reserved strictly for JSON-RPC MCP frames.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from mcp.server.mcpserver import MCPServer

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from gameplay_kg_engine import GameplayKnowledgeGraph  # noqa: E402

mcp = MCPServer(
    "terraria3d-kg",
    instructions=(
        "Gameplay Knowledge Graph MCP for Aetherfall: Terraria 3D2D (`vault/`). "
        "Always query nodes and run impact analysis here BEFORE updating gameplay items, recipes, "
        "heroes, mobs, bosses, skills/VFX, or systems; then upsert Obsidian notes and run kg_sync_gamedata."
    ),
)


def _j(obj: object) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


@mcp.tool()
def kg_status() -> str:
    """Return Gameplay Knowledge Graph overview: node/edge counts by type, broken links, and live drift vs scripts/core/game_data.gd."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.get_status())


@mcp.tool()
def kg_search(query: str, entity_type: str = "", tag: str = "") -> str:
    """Search Obsidian Gameplay Knowledge Graph nodes by keyword (Vietnamese/English/ID), optional entity_type (item/recipe/hero/mob/boss/vfx/station/resource_node/system/hub), or tag."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.search_nodes(query, entity_type, tag))


@mcp.tool()
def kg_get_node(node_id: str, depth: int = 2) -> str:
    """Inspect a gameplay node's full YAML frontmatter, Markdown spec, code_refs, and incoming/outgoing [[wikilink]] neighbors up to `depth` hops."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.get_node_context(node_id, depth))


@mcp.tool()
def kg_impact_analysis(node_id: str) -> str:
    """Analyze upstream dependencies and downstream impacts across items, recipes, mobs/bosses, VFX, and recommended GDScript files before changing `node_id`."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.impact_analysis(node_id))


@mcp.tool()
def kg_trace_progression(target_id: str) -> str:
    """Trace the complete crafting & resource/boss drop DAG required to obtain `target_id`."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.trace_progression(target_id))


@mcp.tool()
def kg_upsert_entity(
    folder: str,
    node_id: str,
    frontmatter_json: str,
    markdown_body: str,
    log_reason: str = "",
) -> str:
    """Create or update an Obsidian Gameplay Knowledge Graph node in `vault/<folder>/<node_id>.md` with YAML frontmatter (passed as JSON string), Markdown body containing [[wikilinks]], and automatic decisions-log entry."""
    try:
        fm = json.loads(frontmatter_json)
        if not isinstance(fm, dict):
            return _j({"error": "frontmatter_json must decode to a JSON object."})
    except Exception as exc:
        return _j({"error": f"Invalid frontmatter_json: {exc}"})
    kg = GameplayKnowledgeGraph()
    return _j(kg.upsert_entity(folder, node_id, fm, markdown_body, log_reason))


@mcp.tool()
def kg_sync_gamedata(write_gdscript: bool = True) -> str:
    """Validate Obsidian Vault items & recipes, refresh `vault/.kg_cache/graph_snapshot.json`, and (when write_gdscript=True) compile `ITEMS` & `RECIPES` deterministically into `scripts/core/game_data.gd`."""
    kg = GameplayKnowledgeGraph()
    return _j(kg.sync_gamedata(write_gdscript=write_gdscript))


@mcp.resource("kg://overview")
def resource_overview() -> str:
    """Live JSON status overview of the Terraria 3D2D Gameplay Knowledge Graph."""
    return kg_status()


@mcp.resource("kg://node/{node_id}")
def resource_node(node_id: str) -> str:
    """Full YAML + Markdown + graph neighbor context for a single Gameplay Knowledge Graph node."""
    return kg_get_node(node_id, 2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
