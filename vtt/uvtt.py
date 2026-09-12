"""Universal VTT (.dd2vtt) writer. Spec: positions in grid squares; image is base64 PNG/WEBP."""
import base64, json

def build(map_w, map_h, ppg, walls, portals, image_bytes, lights=(), ambient="ffffffff", baked=True, extra=None):
    doc = {
        "format": 0.3,
        "resolution": {"map_origin": {"x": 0, "y": 0}, "map_size": {"x": map_w, "y": map_h}, "pixels_per_grid": ppg},
        "line_of_sight": [[{"x": round(a[0], 4), "y": round(a[1], 4)}, {"x": round(b[0], 4), "y": round(b[1], 4)}] for a, b in walls],
        "objects_line_of_sight": [],
        "portals": list(portals),
        "environment": {"baked_lighting": baked, "ambient_light": ambient},
        "lights": list(lights),
        "software": "umberhall-vtt", "creator": "Umberhall generator",
        "image": base64.b64encode(image_bytes).decode("ascii"),
    }
    if extra: doc.update(extra)
    return doc

def write(path, doc):
    with open(path, "w") as f: json.dump(doc, f, separators=(",", ":"))
