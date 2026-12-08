#!/usr/bin/env python3
"""Build an editable Excalidraw file from a positioned scene plan."""

import argparse
import json
from pathlib import Path
from unicodedata import combining, east_asian_width
from zlib import crc32


INK = "#263243"
SIDES = {
    "north": (0.5, 0.0, 0, -1),
    "east": (1.0, 0.5, 1, 0),
    "south": (0.5, 1.0, 0, 1),
    "west": (0.0, 0.5, -1, 0),
}
BINDING_GAP = 6


def element(element_id, kind, x, y, width, height):
    return {
        "id": element_id,
        "type": kind,
        "x": x,
        "y": y,
        "width": width,
        "height": height,
        "angle": 0,
        "strokeColor": INK,
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": None,
        "seed": crc32(element_id.encode()) & 0x7FFFFFFF,
        "version": 1,
        "versionNonce": 0,
        "isDeleted": False,
        "boundElements": [],
        "updated": 1,
        "link": None,
        "locked": False,
    }


def shape(element_id, spec, is_zone=False):
    kind = spec.get("shape", "rectangle")
    if kind not in {"rectangle", "ellipse", "diamond"}:
        raise ValueError(f"Unknown shape {kind!r} for {element_id}")
    width, height = spec["width"], spec["height"]
    if min(width, height) <= 0:
        raise ValueError(f"{element_id} must have positive dimensions")
    item = element(element_id, kind, spec["x"], spec["y"], width, height)
    item.update(
        backgroundColor=spec.get("fill", "transparent" if is_zone else "#e8f2ff"),
        strokeColor=spec.get("stroke", "#cdd5df" if is_zone else INK),
        strokeStyle=spec.get("strokeStyle", "solid"),
        roughness=0 if is_zone else 1,
        strokeWidth=1 if is_zone else 2,
        roundness={"type": 3} if kind == "rectangle" else None,
    )
    return item


def text_element(element_id, spec, container=None):
    text = spec["text"]
    font_size = spec.get("fontSize", 20)
    align = spec.get("align", "left")
    line_height = 1.25
    lines = text.split("\n")
    # The editor remeasures glyphs using its actual fonts on import.
    width = round(font_size * max(
        sum(1 if east_asian_width(char) in {"W", "F"} else 0.6
            for char in line if not combining(char))
        for line in lines
    ), 2)
    height = round(font_size * line_height * len(lines), 2)
    if width <= 0 or height <= 0:
        raise ValueError(f"{element_id} must contain visible text and use a positive font size")

    if container is not None:
        align = "center"
        x = container["x"] + (container["width"] - width) / 2
        y = container["y"] + (container["height"] - height) / 2
        container["boundElements"].append({"id": element_id, "type": "text"})
    else:
        offset = {"left": 0, "center": 0.5, "right": 1}[align]
        x, y = spec["x"] - width * offset, spec["y"]

    item = element(element_id, "text", x, y, width, height)
    item.update(
        strokeColor=spec.get("color", INK),
        text=text,
        originalText=text,
        fontSize=font_size,
        fontFamily=5,
        lineHeight=line_height,
        textAlign=align,
        verticalAlign="middle" if container else "top",
        containerId=container["id"] if container else None,
        autoResize=True,
    )
    return item


def endpoint(nodes, spec, edge_id):
    node_id, side = spec
    if not isinstance(node_id, str):
        return (node_id, side), None
    node = nodes[node_id]
    ratio_x, ratio_y, dx, dy = SIDES[side]
    x = node["x"] + node["width"] * ratio_x + BINDING_GAP * dx
    y = node["y"] + node["height"] * ratio_y + BINDING_GAP * dy
    node["boundElements"].append({"id": edge_id, "type": "arrow"})
    binding = {
        "elementId": node["id"],
        "focus": 0,
        "gap": BINDING_GAP,
        "fixedPoint": [ratio_x, ratio_y],
        "mode": "orbit",
    }
    return (x, y), binding


def arrow(element_id, spec, nodes):
    is_line = spec.get("line", False)
    if is_line and any(isinstance(spec[key][0], str) for key in ("from", "to")):
        raise ValueError(f"{element_id} needs free endpoints for a plain line")
    start, start_binding = endpoint(nodes, spec["from"], element_id)
    end, end_binding = endpoint(nodes, spec["to"], element_id)
    x, y = start
    points = [start, *(tuple(point) for point in spec.get("via", [])), end]
    if any(a == b for a, b in zip(points, points[1:])):
        raise ValueError(f"{element_id} contains a zero-length arrow segment")
    xs, ys = zip(*points)
    item = element(
        element_id, "line" if is_line else "arrow", x, y, max(xs) - min(xs), max(ys) - min(ys)
    )
    item.update(
        strokeColor=spec.get("stroke", INK),
        strokeStyle=spec.get("strokeStyle", "solid"),
        roughness=0,
        points=[[px - x, py - y] for px, py in points],
        lastCommittedPoint=None,
        startBinding=start_binding,
        endBinding=end_binding,
        startArrowhead=None,
        endArrowhead=None if is_line else "arrow",
        elbowed=False,
    )
    return item


def build_scene(plan):
    zones = []
    zone_ids = set()
    for spec in plan.get("zones", []):
        zone_id = spec["id"]
        if zone_id in zone_ids:
            raise ValueError(f"Duplicate zone ID: {zone_id}")
        zone_ids.add(zone_id)
        zones.append(shape(f"zone-{zone_id}", spec, is_zone=True))

    nodes = {}
    labels = []
    for spec in plan.get("nodes", []):
        node_id = spec["id"]
        if node_id in nodes:
            raise ValueError(f"Duplicate node ID: {node_id}")
        node = shape(f"node-{node_id}", spec)
        nodes[node_id] = node
        labels.append(text_element(
            f"label-{node_id}",
            {"text": spec["label"], "fontSize": spec.get("fontSize", 20)},
            node,
        ))

    arrows = [
        arrow(f"edge-{index}", spec, nodes)
        for index, spec in enumerate(plan.get("edges", []), start=1)
    ]
    notes = [
        text_element(f"text-{index}", spec)
        for index, spec in enumerate(plan.get("texts", []), start=1)
    ]
    elements = [*zones, *arrows, *nodes.values(), *labels, *notes]
    if not elements:
        raise ValueError("The scene needs at least one element")
    return {
        "type": "excalidraw",
        "version": 2,
        "source": "https://excalidraw.com",
        "elements": elements,
        "appState": {"viewBackgroundColor": plan.get("background", "#ffffff")},
        "files": {},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        output = json.dumps(build_scene(plan), ensure_ascii=False, indent=2, allow_nan=False)
        args.output.write_text(output + "\n", encoding="utf-8")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f"{args.plan}: {error}\n")


if __name__ == "__main__":
    main()
