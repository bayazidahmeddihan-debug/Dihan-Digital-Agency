import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

def text_to_path(font_path, text, size, x=0, y=0, tracking=0.0):
    """Return (svg_path_d, advance_width) for text at given size, baseline at y, origin at x.
    tracking in em units (e.g. -0.02)."""
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob); hbfont = hb.Font(face)
    upem = face.upem
    hbfont.scale = (upem, upem)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    tt = TTFont(font_path); gs = tt.getGlyphSet(); order = tt.getGlyphOrder()
    s = size / upem
    pen_d = []
    cx = x
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        gx = cx + pos.x_offset * s
        gy = y - pos.y_offset * s
        p = SVGPathPen(gs)
        tp = TransformPen(p, (s, 0, 0, -s, gx, gy))
        gs[gname].draw(tp)
        d = p.getCommands()
        if d: pen_d.append(d)
        cx += pos.x_advance * s + tracking * size
    return " ".join(pen_d), cx - x
