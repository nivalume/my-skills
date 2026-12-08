# Scene format

Author a small JSON scene plan, then run the builder using its path relative to the skill.

```sh
python3 scripts/build_scene.py diagram.scene.json diagram.excalidraw
```

See [example.scene.json](example.scene.json) for a complete plan with a main path, a dashed retry loop, a dead-letter branch, and editable connector labels.

| Field | Purpose |
| --- | --- |
| `background` | Optional page color. Defaults to white. |
| `zones` | Optional rectangles drawn behind the diagram. Specify `id`, `x`, `y`, `width`, `height`, and optionally `fill`, `stroke`, and `strokeStyle`. Add headings as separate text. |
| `nodes` | Specify `id`, `label`, `x`, `y`, `width`, and `height`. Optional `shape` is `rectangle`, `ellipse`, or `diamond`. Use `fill`, `stroke`, and `fontSize` to set hierarchy. Only the rectangle gets rounded corners. |
| `edges` | For `from` and `to`, use `["node-id", "east"]` to bind to a node or `[x, y]` for a free endpoint. Sides are `north`, `east`, `south`, and `west`. Optional `via` lists absolute `[x, y]` bends, `stroke` sets the ink, and `strokeStyle` accepts `solid`, `dashed`, or `dotted`. Set `"line": true` for a plain line without an arrowhead. |
| `texts` | Use for titles, edge labels, lane headings, and notes. Required fields are `text`, `x`, and `y`, with optional `fontSize`, `color`, and `align` (`left`, `center`, or `right`). The x coordinate anchors the chosen alignment. |

- Coordinates are absolute scene units. Use explicit line breaks for labels that need two lines. The builder estimates text bounds, so check actual glyph sizes in the preview, especially for CJK and mixed-width labels. Diamonds and ellipses have narrower interiors than rectangles of the same width.
- Put the first and last segments of bent arrows perpendicular to the selected node sides. Use separate, parallel tracks for arrows sharing a lane. Move edge labels along with their arrow when editing the layout.
- For sequence diagrams, use plain vertical lines for lifelines and free endpoints for message arrows on those lifelines.
- Keep the plan for reproducibility when it is useful to the user. Open the resulting file directly in Excalidraw or in an editor with an Excalidraw viewer.

[Excalidraw SDK element reference](https://plus.excalidraw.com/docs/sdk/excalidraw/api/excalidraw-element-skeleton) · [Export utilities](https://plus.excalidraw.com/docs/sdk/excalidraw/api/utils/export)
