"""World map helper for news-image front pages (v2, written fresh).

Dot-grid equirectangular world map + numbered pins.
No external data files; continents are simplified hand-drawn polygons
in (lon, lat). Used by build_news_image.py.
"""

# Simplified continent outlines as (lon, lat) polygons.
# Rough but recognisable at small sizes. Coordinates are approximate.
CONTINENTS = [
    # North America
    [(-168, 66), (-155, 58), (-140, 60), (-130, 55), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-108, 24), (-105, 20),
     (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-79, 9),
     (-81, 13), (-84, 16), (-88, 21), (-90, 21), (-87, 26),
     (-84, 30), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
     (-68, 45), (-60, 47), (-55, 47), (-60, 52), (-65, 60),
     (-68, 58), (-78, 62), (-85, 66), (-92, 66), (-95, 69),
     (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-168, 66)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
     (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
     (-74, -50), (-69, -52), (-65, -55), (-66, -48), (-62, -41),
     (-58, -34), (-52, -32), (-48, -28), (-41, -23), (-39, -15),
     (-35, -8), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
     (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10), (-79, 9)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46),
     (0, 44), (3, 43), (7, 44), (10, 44), (12, 46),
     (14, 45), (19, 46), (23, 40), (26, 40), (30, 36),
     (36, 36), (35, 42), (30, 46), (28, 46), (24, 45),
     (20, 44), (18, 40), (15, 38), (12, 38), (8, 37),
     (0, 36), (-6, 36), (-10, 36)],
    # Africa
    [(-17, 15), (-16, 20), (-15, 27), (-10, 31), (-5, 35),
     (0, 36), (10, 37), (11, 34), (20, 32), (30, 31),
     (32, 31), (35, 28), (38, 22), (43, 12), (48, 11),
     (51, 11), (51, 2), (48, -5), (42, -10), (40, -15),
     (36, -20), (33, -26), (28, -33), (20, -35), (17, -32),
     (15, -27), (13, -20), (12, -14), (13, -10), (9, -1),
     (9, 4), (6, 4), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    # Asia
    [ (35, 36), (36, 42), (41, 42), (44, 40), (48, 39),
     (50, 38), (53, 39), (54, 42), (57, 45), (60, 46),
     (63, 46), (66, 46), (70, 48), (73, 50), (75, 52),
     (80, 55), (85, 58), (90, 60), (95, 62), (100, 65),
     (105, 68), (110, 68), (115, 70), (120, 72), (125, 72),
     (130, 72), (135, 72), (140, 72), (145, 72), (150, 70),
     (155, 69), (160, 69), (165, 66), (170, 66), (178, 65),
     (178, 62), (170, 60), (162, 58), (158, 53), (156, 51),
     (150, 59), (145, 60), (142, 55), (140, 48), (138, 42),
     (135, 35), (130, 33), (127, 35), (124, 40), (122, 38),
     (120, 32), (118, 25), (112, 22), (108, 18), (105, 10),
     (103, 8), (100, 6), (98, 10), (97, 16), (94, 17),
     (92, 22), (89, 22), (86, 20), (83, 18), (80, 15),
     (77, 8), (76, 10), (74, 15), (72, 20), (70, 22),
     (66, 25), (62, 25), (58, 26), (56, 27), (54, 27),
     (52, 28), (50, 30), (48, 30), (44, 29), (42, 28),
     (40, 30), (38, 32), (36, 36), (35, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
     (113, -22)],
    # United Kingdom (small, for the map to read)
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57),
     (0, 53), (1, 51), (-2, 50), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35),
     (140, 36), (141, 39), (141, 42), (143, 44), (145, 44),
     (143, 42), (141, 40), (140, 38), (139, 37), (137, 37),
     (135, 34), (133, 34), (131, 33), (130, 31)],
]


def _point_in_polygon(lon, lat, poly):
    """Ray-casting point-in-polygon test."""
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)):
            x_int = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < x_int:
                inside = not inside
        j = i
    return inside


def is_land(lon, lat):
    """True if the (lon, lat) point is on a simplified continent."""
    for poly in CONTINENTS:
        if _point_in_polygon(lon, lat, poly):
            return True
    return False


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    """Equirectangular projection into the given box."""
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (90.0 - lat) / 180.0 * h
    return x, y


def draw_map(draw, x0, y0, w, h, pins, dot_color=(120, 130, 150),
             pin_color=(192, 57, 43), pin_text_color=(255, 255, 255)):
    """Draw a dot-grid world map in the box (x0, y0, w, h).

    pins: list of (number, lon, lat, dx, dy) — dx/dy are small pixel
    offsets so pins sharing a city do not overlap exactly.
    Returns the list of pin pixel positions (for verification).
    """
    step = 5.0  # degrees between dots
    r = 1.6
    lon = -180.0
    while lon < 180.0:
        lat = -58.0
        while lat <= 84.0:
            if is_land(lon, lat):
                x, y = lonlat_to_xy(lon, lat, x0, y0, w, h)
                draw.ellipse([x - r, y - r, x + r, y + r],
                             fill=dot_color)
            lat += step
        lon += step
    # pins (numbered circles)
    positions = []
    for num, plon, plat, dx, dy in pins:
        x, y = lonlat_to_xy(plon, plat, x0, y0, w, h)
        x += dx
        y += dy
        pr = 8
        draw.ellipse([x - pr, y - pr, x + pr, y + pr],
                     fill=pin_color, outline=(255, 255, 255), width=1)
        positions.append((num, x, y))
    return positions
