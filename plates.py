"""Put the parts of one colour on one plate, as 3MF files with every part a separate object.

    uv run python plates.py        # reads print/*.stl, writes print/plates/*.3mf
"""
import zipfile
from pathlib import Path

import numpy as np
import trimesh

BED = 256
GAP = 16          # room for a brim on each part
HERE = Path(__file__).parent / "print"
# name: [(file, quarter turns, column, row)]
PLATES = {
    "pink_2_ring_drawers": [("double_low", 0, 0, 0), ("double_low", 0, 1, 0)],
    "blue_2_necklace_trays": [("double_tray", 0, 0, 0), ("double_tray", 0, 1, 0)],
    "white_2_frames_USE_BRIM": [("double_frame", 0, 0, 0), ("double_frame", 0, 1, 0)],
    "clear_2_double_covers_1_tall_cover": [("double_cover", 0, 0, 0), ("double_cover", 0, 1, 0), ("tall_cover", 1, 0, 1)],
}


def place(items):
    """Lay the parts out in rows and centre the lot on the bed."""
    out, y = [], 0
    for row in sorted({i[3] for i in items}):
        x = deep = 0
        for name, turns, _, _ in sorted((i for i in items if i[3] == row), key=lambda i: i[2]):
            m = trimesh.load(HERE / f"{name}.stl")
            m.apply_transform(trimesh.transformations.rotation_matrix(turns * np.pi / 2, [0, 0, 1]))
            m.apply_translation([x, y, 0] - m.bounds[0])
            out.append((name, m))
            x, deep = x + m.extents[0] + GAP, max(deep, m.extents[1])
        y += deep + GAP
    lo = np.min([m.bounds[0] for _, m in out], 0)
    hi = np.max([m.bounds[1] for _, m in out], 0)
    assert (hi - lo)[:2].max() < BED - 10, "does not fit the bed"
    for _, m in out:
        m.apply_translation([*(BED / 2 - (lo + hi)[:2] / 2), 0])
    return out


def write_3mf(path, parts):
    ns = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
    objs, build, seen = [], [], {}
    for n, (name, m) in enumerate(parts, 1):
        seen[name] = seen.get(name, 0) + 1
        v = "".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in m.vertices)
        t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
        objs.append(f'<object id="{n}" type="model" name="{name}_{seen[name]}"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
        build.append(f'<item objectid="{n}"/>')
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    files = {
        "[Content_Types].xml": head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>',
        "_rels/.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>',
        "3D/3dmodel.model": head + f'<model unit="millimeter" xml:lang="en-US" xmlns="{ns}"><resources>{"".join(objs)}</resources><build>{"".join(build)}</build></model>',
    }
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for f, text in files.items():
            z.writestr(zipfile.ZipInfo(f), text, zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    (HERE / "plates").mkdir(exist_ok=True)
    for plate, items in PLATES.items():
        parts = place(items)
        write_3mf(HERE / "plates" / f"{plate}.3mf", parts)
        print(plate, [m.bounds.round(1)[:, :2].tolist() for _, m in parts])
