"""Draws the unit pictures (buttons, cubes, tiles, blocks, paper clips, craft sticks) used under objects in the Grade 1 length figures."""
INK = "#4a3b32"
def unit_svg(unit, x, w, fill, y0=40):
    """Return SVG markup (plain quotes) for one unit lying under an object, x = left edge, w = width of the unit."""
    if unit == "buttons":
        cx, cy, r = x + w / 2.0, y0 + w / 2.0, w / 2.0 - 1
        o = max(2.2, w * 0.14)
        holes = "".join('<circle cx="%.1f" cy="%.1f" r="1.7" fill="%s"/>' % (cx + dx, cy + dy, INK) for dx, dy in ((-o, -o), (o, -o), (-o, o), (o, o)))
        return ('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="2"/>'
                '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.2" opacity=".55"/>%s') % (cx, cy, r, fill, INK, cx, cy, r - 3.5, INK, holes)
    if unit == "cubes":
        return ('<rect x="%.1f" y="%d" width="%.1f" height="%.1f" rx="2" fill="%s" stroke="%s" stroke-width="2"/>'
                '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fff" opacity=".3" stroke="%s" stroke-width="1" stroke-opacity=".5"/>') % (x + 1, y0, w - 2, w - 2, fill, INK, x + 5, y0 + 4, w - 10, w - 10, INK)
    if unit == "tiles":
        return ('<rect x="%.1f" y="%d" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="2"/>'
                '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#fff" stroke-width="1.6" opacity=".85"/>') % (x + 1, y0, w - 2, w - 2, fill, INK, x + 4.5, y0 + 3.5, w - 9, w - 9)
    if unit == "blocks":
        return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2" fill="%s" stroke="%s" stroke-width="2"/>'
                '<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="2.6" fill="%s" stroke="%s" stroke-width="1.5"/>') % (x + 1, y0 + 4, w - 2, w - 6, fill, INK, x + w * 0.3, y0 + 3, fill, INK, x + w * 0.7, y0 + 3, fill, INK)
    if unit == "paper clips":
        return ('<rect x="%.1f" y="%d" width="%.1f" height="15" rx="7.5" fill="none" stroke="#7b8794" stroke-width="2"/>'
                '<rect x="%.1f" y="%d" width="%.1f" height="7" rx="3.5" fill="none" stroke="#7b8794" stroke-width="2"/>') % (x + 1, y0 + 3, w - 2, x + 6, y0 + 7, w - 12)
    if unit == "craft sticks":
        return ('<rect x="%.1f" y="%d" width="%.1f" height="14" rx="3" fill="#e6bd7c" stroke="%s" stroke-width="2"/>'
                '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#b98a4a" stroke-width="1"/><line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#b98a4a" stroke-width="1"/>') % (x + 1, y0 + 3, w - 2, INK, x + 5, y0 + 8, x + w - 5, y0 + 8, x + 5, y0 + 12, x + w - 5, y0 + 12)
    return None
