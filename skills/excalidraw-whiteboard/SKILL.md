---
name: excalidraw-whiteboard
description: >-
  Create or edit editable Excalidraw whiteboards and hand-drawn technical
  diagrams, including architecture, data flow, sequence, and decision
  diagrams. Use when the user asks for an .excalidraw file, an Excalidraw
  canvas, or a hand-drawn technical whiteboard.
---

# Excalidraw Whiteboard

Deliver a native `.excalidraw` scene with editable shapes, labels, and connectors. Use the user's language and preserve identifiers such as API paths and service names.

1. Write down what the reader should understand in one sentence. Choose a primary reading direction. For architecture, arrange stages along an axis and use light bands for real boundaries or execution modes. For a process, place the common path on the axis and branch off it. For a sequence, align participants across the top and order events downward.
2. Give the page one clear title and add a subtitle only when it explains the takeaway. Aim for 4–10 principal nodes per view. Use two or three pastel accents to convey roles, with dark lettering and neutral ink for structure. Use one visual emphasis for the main decision, path, or boundary.
3. Lay out nodes with consistent dimensions by role. A distinct shape can distinguish a person or decision from a service. Choose what each arrow follows, such as the data or the initiator of an action. A verb label should read naturally from its source to its destination. Show behavior central to the takeaway with a visible path. Keep connector weights consistent and use a dashed line for one named meaning, such as retry or an asynchronous handoff. Give connector labels nearly the same type size as node labels. Size visual groups to their contents and keep text clear of lines and bends.
4. Read [the scene format](references/scene-format.md) and use `scripts/build_scene.py` for new diagrams. It creates native bound text and arrows with Python 3 and the standard library. Preserve IDs, user-drawn elements, and file attachments when making targeted edits to an existing scene.
5. Preview with Excalidraw or its SDK when available. At fit-to-page, check reading order, arrow direction, contrast, label clearance, and whether the intended message is visible at a glance. Inspect smaller text at 100%. Reposition elements, shorten labels, or simplify the scene based on what you see. Deliver the editable file and a rendered preview when you have one.
