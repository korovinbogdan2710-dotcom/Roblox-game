"""
Генератор детализированного файла Roblox Studio (.rbxlx) «Казань 1989: Улицы и Конторы».
Включает реалистичные 3D-модели домов, советских авто с цилиндрическими колёсами,
освещение Future + Atmosphere + Bloom, граффити «ТеплоКонтроль!», вывески по фото
(ОМ № 5, Комната образцового быта, плакат рекордов), слоты SoundService/GameAudio и все Luau-скрипты.
"""

import math
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
OUTPUT_FILE = ROOT_DIR / "SlovoPatsana.rbxlx"

MATERIALS = {
    "Plastic": 256,
    "SmoothPlastic": 272,
    "Neon": 288,
    "Wood": 512,
    "WoodPlanks": 528,
    "Marble": 784,
    "Slate": 800,
    "Concrete": 816,
    "Granite": 832,
    "Brick": 848,
    "Pebble": 864,
    "Cobblestone": 880,
    "CorrodedMetal": 1040,
    "DiamondPlate": 1056,
    "Metal": 1088,
    "Grass": 1280,
    "Sand": 1296,
    "Fabric": 1312,
    "Snow": 1328,
    "Ice": 1536,
    "Glass": 1568,
}

BRICK_COLORS = {
    "Medium stone grey": 194,
    "Bright orange": 106,
    "Steel blue": 23,
    "Earth green": 141,
    "Crimson": 21,
}

_ref_counter = 0


def next_ref() -> str:
    global _ref_counter
    _ref_counter += 1
    return f"RBX{_ref_counter:06d}"


def make_item(parent: ET.Element, class_name: str, name: str | None = None) -> ET.Element:
    item = ET.SubElement(parent, "Item", {"class": class_name, "referent": next_ref()})
    props = ET.SubElement(item, "Properties")
    if name is not None:
        add_string(props, "Name", name)
    return item


def get_props(item: ET.Element) -> ET.Element:
    return item.find("Properties")


def add_string(props: ET.Element, name: str, val: str):
    el = ET.SubElement(props, "string", {"name": name})
    el.text = val


def add_bool(props: ET.Element, name: str, val: bool):
    el = ET.SubElement(props, "bool", {"name": name})
    el.text = "true" if val else "false"


def add_int(props: ET.Element, name: str, val: int):
    el = ET.SubElement(props, "int", {"name": name})
    el.text = str(val)


def add_float(props: ET.Element, name: str, val: float):
    el = ET.SubElement(props, "float", {"name": name})
    el.text = f"{val:.4f}"


def add_token(props: ET.Element, name: str, val: int):
    el = ET.SubElement(props, "token", {"name": name})
    el.text = str(val)


def add_color3(props: ET.Element, name: str, rgb: tuple[int, int, int]):
    el = ET.SubElement(props, "Color3", {"name": name})
    ET.SubElement(el, "R").text = f"{rgb[0] / 255.0:.4f}"
    ET.SubElement(el, "G").text = f"{rgb[1] / 255.0:.4f}"
    ET.SubElement(el, "B").text = f"{rgb[2] / 255.0:.4f}"


def add_vector2(props: ET.Element, name: str, x: float, y: float):
    el = ET.SubElement(props, "Vector2", {"name": name})
    ET.SubElement(el, "X").text = f"{x:.2f}"
    ET.SubElement(el, "Y").text = f"{y:.2f}"


def add_vector3(props: ET.Element, name: str, vec: tuple[float, float, float]):
    el = ET.SubElement(props, "Vector3", {"name": name})
    ET.SubElement(el, "X").text = f"{vec[0]:.4f}"
    ET.SubElement(el, "Y").text = f"{vec[1]:.4f}"
    ET.SubElement(el, "Z").text = f"{vec[2]:.4f}"


def add_udim2(props: ET.Element, name: str, xs: float, xo: int, ys: float, yo: int):
    el = ET.SubElement(props, "UDim2", {"name": name})
    ET.SubElement(el, "XS").text = f"{xs:.4f}"
    ET.SubElement(el, "XO").text = str(xo)
    ET.SubElement(el, "YS").text = f"{ys:.4f}"
    ET.SubElement(el, "YO").text = str(yo)


def add_cframe(props: ET.Element, name: str, pos: tuple[float, float, float], rot_y_deg: float = 0.0):
    rad = math.radians(rot_y_deg)
    c = math.cos(rad)
    s = math.sin(rad)
    el = ET.SubElement(props, "CoordinateFrame", {"name": name})
    ET.SubElement(el, "X").text = f"{pos[0]:.4f}"
    ET.SubElement(el, "Y").text = f"{pos[1]:.4f}"
    ET.SubElement(el, "Z").text = f"{pos[2]:.4f}"
    ET.SubElement(el, "R00").text = f"{c:.4f}"
    ET.SubElement(el, "R01").text = "0"
    ET.SubElement(el, "R02").text = f"{s:.4f}"
    ET.SubElement(el, "R10").text = "0"
    ET.SubElement(el, "R11").text = "1"
    ET.SubElement(el, "R12").text = "0"
    ET.SubElement(el, "R20").text = f"{-s:.4f}"
    ET.SubElement(el, "R21").text = "0"
    ET.SubElement(el, "R22").text = f"{c:.4f}"


def add_part(
    parent: ET.Element,
    name: str,
    pos: tuple[float, float, float],
    size: tuple[float, float, float],
    color: tuple[int, int, int],
    material: str = "Concrete",
    anchored: bool = True,
    can_collide: bool = True,
    transparency: float = 0.0,
    rot_y_deg: float = 0.0,
    shape: int = 1,
) -> ET.Element:
    part = make_item(parent, "Part", name)
    p = get_props(part)
    add_bool(p, "Anchored", anchored)
    add_bool(p, "CanCollide", can_collide)
    add_color3(p, "Color", color)
    add_token(p, "Material", MATERIALS[material])
    add_vector3(p, "Size", size)
    add_cframe(p, "CFrame", pos, rot_y_deg)
    add_float(p, "Transparency", transparency)
    add_token(p, "TopSurface", 0)
    add_token(p, "BottomSurface", 0)
    add_token(p, "shape", shape)
    return part


def add_point_light(parent: ET.Element, color: tuple[int, int, int], brightness: float = 1.6, rng: float = 34.0):
    light = make_item(parent, "PointLight", "LampLight")
    p = get_props(light)
    add_color3(p, "Color", color)
    add_float(p, "Brightness", brightness)
    add_float(p, "Range", rng)
    add_bool(p, "Shadows", True)
    return light


def make_hd_surface_gui(part: ET.Element, face: int, canvas_w: int = 1024, canvas_h: int = 512) -> ET.Element:
    sg = make_item(part, "SurfaceGui", "SignGui")
    sp = get_props(sg)
    add_token(sp, "Face", face)
    add_token(sp, "SizingMode", 0)  # FixedSize — идеальная чёткость без пикселизации!
    add_vector2(sp, "CanvasSize", canvas_w, canvas_h)
    add_bool(sp, "LightInfluence", True)
    return sg


def add_gui_frame(parent: ET.Element, name: str, pos: tuple[float, int, float, int], size: tuple[float, int, float, int], bg: tuple[int, int, int], trans: float = 0.0) -> ET.Element:
    fr = make_item(parent, "Frame", name)
    fp = get_props(fr)
    add_udim2(fp, "Position", *pos)
    add_udim2(fp, "Size", *size)
    add_color3(fp, "BackgroundColor3", bg)
    add_float(fp, "BackgroundTransparency", trans)
    add_int(fp, "BorderSizePixel", 0)
    return fr


def add_gui_label(parent: ET.Element, name: str, pos: tuple[float, int, float, int], size: tuple[float, int, float, int], text: str, color: tuple[int, int, int], font: int = 20) -> ET.Element:
    lbl = make_item(parent, "TextLabel", name)
    lp = get_props(lbl)
    add_udim2(lp, "Position", *pos)
    add_udim2(lp, "Size", *size)
    add_string(lp, "Text", text)
    add_color3(lp, "TextColor3", color)
    add_float(lp, "BackgroundTransparency", 1.0)
    add_bool(lp, "TextScaled", True)
    add_bool(lp, "TextWrapped", True)
    add_token(lp, "Font", font)
    return lbl


def add_sign(
    parent: ET.Element,
    name: str,
    pos: tuple[float, float, float],
    size: tuple[float, float, float],
    bg_color: tuple[int, int, int],
    text: str,
    text_color: tuple[int, int, int] = (255, 245, 220),
    rot_y_deg: float = 0.0,
    face: int = 5,
    border_color: tuple[int, int, int] | None = None,
):
    board = add_part(parent, name, pos, size, bg_color, "Metal", rot_y_deg=rot_y_deg)
    sg = make_hd_surface_gui(board, face, 1024, 320)
    bg = add_gui_frame(sg, "Bg", (0, 0, 0, 0), (1, 0, 1, 0), bg_color, 0.0)
    if border_color:
        stroke = make_item(bg, "UIStroke", "Border")
        sp = get_props(stroke)
        add_color3(sp, "Color", border_color)
        add_float(sp, "Thickness", 10.0)
    add_gui_label(bg, "Label", (0.04, 0, 0.08, 0), (0.92, 0, 0.84, 0), text, text_color, font=20)
    return board


# === АВТОРСКИЕ ВЫВЕСКИ И ГРАФФИТИ ПО ФОТО ПОЛЬЗОВАТЕЛЯ ===

def build_om5_plaque(parent: ET.Element, pos: tuple[float, float, float], face: int = 2):
    """Синяя эмалированная табличка «МИНИСТЕРСТВО ВНУТРЕННИХ ДЕЛ СССР • ОТДЕЛЕНИЕ МИЛИЦИИ № 5» с болтами."""
    plaque = add_part(parent, "Plaque_OM5", pos, (7.6, 5.2, 0.25), (32, 72, 146), "Metal")
    sg = make_hd_surface_gui(plaque, face, 1024, 700)
    bg = add_gui_frame(sg, "Plate", (0, 0, 0, 0), (1, 0, 1, 0), (34, 76, 152))
    inner = add_gui_frame(bg, "GoldBorder", (0.025, 0, 0.03, 0), (0.95, 0, 0.94, 0), (34, 76, 152))
    st = make_item(inner, "UIStroke", "Stroke")
    add_color3(get_props(st), "Color", (212, 178, 118))
    add_float(get_props(st), "Thickness", 8.0)

    add_gui_label(inner, "L1", (0.04, 0, 0.06, 0), (0.92, 0, 0.12, 0), "МИНИСТЕРСТВО ВНУТРЕННИХ ДЕЛ СССР", (220, 186, 126), font=19)
    add_gui_label(inner, "L2", (0.04, 0, 0.22, 0), (0.92, 0, 0.26, 0), "ОТДЕЛЕНИЕ", (220, 186, 126), font=20)
    add_gui_label(inner, "L3", (0.04, 0, 0.48, 0), (0.92, 0, 0.26, 0), "МИЛИЦИИ № 5", (220, 186, 126), font=20)
    add_gui_label(inner, "L4", (0.04, 0, 0.77, 0), (0.92, 0, 0.18, 0), "г. КАЗАНЬ • СОВЕТСКИЙ РАЙОН", (220, 186, 126), font=19)

    for bx, by in ((0.03, 0.04), (0.95, 0.04), (0.03, 0.92), (0.95, 0.92)):
        add_gui_frame(bg, f"Bolt_{bx}_{by}", (bx, 0, by, 0), (0.02, 0, 0.035, 0), (195, 165, 115))


def build_obraztsovy_byt_plaque(parent: ET.Element, pos: tuple[float, float, float], face: int = 0):
    """Белая эмалированная табличка «КОМНАТА ОБРАЗЦОВОГО БЫТА» с 4 чёрными винтами по углам."""
    plaque = add_part(parent, "Plaque_ObraztsovyByt", pos, (0.25, 3.2, 6.8), (235, 228, 212), "Metal")
    sg = make_hd_surface_gui(plaque, face, 1024, 480)
    bg = add_gui_frame(sg, "Enamel", (0, 0, 0, 0), (1, 0, 1, 0), (238, 232, 214))
    inner = add_gui_frame(bg, "InnerRim", (0.03, 0, 0.05, 0), (0.94, 0, 0.90, 0), (238, 232, 214))
    st = make_item(inner, "UIStroke", "Rim")
    add_color3(get_props(st), "Color", (155, 82, 48))
    add_float(get_props(st), "Thickness", 6.0)

    add_gui_label(inner, "L1", (0.06, 0, 0.12, 0), (0.88, 0, 0.34, 0), "КОМНАТА", (202, 68, 42), font=20)
    add_gui_label(inner, "L2", (0.04, 0, 0.52, 0), (0.92, 0, 0.36, 0), "ОБРАЗЦОВОГО БЫТА", (202, 68, 42), font=20)

    for bx, by in ((0.02, 0.04), (0.95, 0.04), (0.02, 0.90), (0.95, 0.90)):
        add_gui_frame(bg, f"Screw_{bx}_{by}", (bx, 0, by, 0), (0.03, 0, 0.06, 0), (36, 34, 34))


def build_teplokontrol_graffiti(parent: ET.Element, pos: tuple[float, float, float], rot_y: float = 0.0, face: int = 2):
    """Граффити-стена «ТеплоКонтроль!» с короной над Т и эмблемой К+Корона (по фото 1 и 2)."""
    wall = add_part(parent, "GraffitiWall_Teplokontrol", pos, (14.0, 7.2, 0.8), (158, 160, 162), "Concrete", rot_y_deg=rot_y)
    sg = make_hd_surface_gui(wall, face, 1024, 520)
    bg = add_gui_frame(sg, "ConcreteBg", (0, 0, 0, 0), (1, 0, 1, 0), (170, 172, 174), 0.1)

    # Корона над буквой Т + надпись «ТеплоКонтроль!» + 3D-эмблема К
    add_gui_label(bg, "Crown", (0.05, 0, 0.04, 0), (0.20, 0, 0.22, 0), "♛", (32, 28, 30), font=20)
    add_gui_label(bg, "Title", (0.06, 0, 0.22, 0), (0.88, 0, 0.28, 0), "Тепло Контроль!", (24, 24, 26), font=20)
    add_gui_frame(bg, "UnderlineL", (0.08, 0, 0.51, 0), (0.34, 0, 0.025, 0), (24, 24, 26))
    add_gui_frame(bg, "UnderlineR", (0.48, 0, 0.51, 0), (0.42, 0, 0.025, 0), (24, 24, 26))
    # Эмблема снизу: корона + К
    add_gui_label(bg, "EmblemCrown", (0.38, 0, 0.54, 0), (0.24, 0, 0.20, 0), "👑", (205, 58, 36), font=20)
    add_gui_label(bg, "EmblemK", (0.38, 0, 0.72, 0), (0.24, 0, 0.22, 0), "K", (24, 24, 26), font=20)

    # Красный баллончиковый символ короны с обратной стороны стены (по фото 2!)
    back_face = 5 if face == 2 else 2
    sg2 = make_hd_surface_gui(wall, back_face, 512, 512)
    dark = add_gui_frame(sg2, "DarkWall", (0, 0, 0, 0), (1, 0, 1, 0), (32, 36, 38))
    add_gui_label(dark, "RedCrown", (0.14, 0, 0.14, 0), (0.72, 0, 0.56, 0), "♛", (215, 62, 28), font=20)
    add_gui_frame(dark, "Bar1", (0.34, 0, 0.72, 0), (0.32, 0, 0.04, 0), (215, 62, 28))
    add_gui_frame(dark, "Bar2", (0.38, 0, 0.79, 0), (0.24, 0, 0.04, 0), (215, 62, 28))
    add_gui_frame(dark, "Bar3", (0.43, 0, 0.86, 0), (0.14, 0, 0.04, 0), (215, 62, 28))


def build_records_poster(parent: ET.Element, pos: tuple[float, float, float], face: int = 2):
    """Советский спортивный плакат «ВСЕ МИРОВЫЕ РЕКОРДЫ ДОЛЖНЫ БЫТЬ НАШИ!» в качалку (фото 5)."""
    frame_part = add_part(parent, "Poster_Records", pos, (9.4, 6.2, 0.25), (96, 62, 38), "Wood")
    sg = make_hd_surface_gui(frame_part, face, 1024, 680)
    canvas = add_gui_frame(sg, "Canvas", (0.03, 0, 0.04, 0), (0.94, 0, 0.92, 0), (235, 224, 198))
    # Красное знамя слева, беговая дорожка и надпись СССР
    add_gui_frame(canvas, "RedFlag", (0.06, 0, 0.05, 0), (0.26, 0, 0.22, 0), (204, 34, 34))
    add_gui_frame(canvas, "Track", (0.0, 0, 0.58, 0), (1.0, 0, 0.24, 0), (195, 138, 72))
    add_gui_label(canvas, "Runner", (0.32, 0, 0.14, 0), (0.36, 0, 0.62, 0), "СССР", (204, 34, 34), font=20)
    add_gui_label(canvas, "Slogan", (0.03, 0, 0.82, 0), (0.94, 0, 0.16, 0), "ВСЕ МИРОВЫЕ РЕКОРДЫ ДОЛЖНЫ БЫТЬ НАШИ!", (196, 30, 30), font=20)


# === ДЕТАЛИЗИРОВАННАЯ 3D-АРХИТЕКТУРА И ТРАНСПОРТ ===

def build_khrushchevka(parent: ET.Element, name: str, cx: float, cz: float, rot_y: float = 0.0):
    model = make_item(parent, "Model", name)
    w, h, d = 44.0, 32.0, 16.0
    rad = math.radians(rot_y)

    def lpos(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
        return (cx + lx * math.cos(rad) + lz * math.sin(rad), ly, cz - lx * math.sin(rad) + lz * math.cos(rad))

    add_part(model, "Body", lpos(0, h / 2, 0), (w, h, d), (168, 164, 155), "Concrete", rot_y_deg=rot_y)
    add_part(model, "Plinth", lpos(0, 1.3, 0), (w + 0.8, 2.6, d + 0.8), (108, 110, 114), "Slate", rot_y_deg=rot_y)
    # Карниз, рубероидная крыша и вентшахты/антенны
    add_part(model, "Cornice", lpos(0, h + 0.3, 0), (w + 1.6, 0.8, d + 1.6), (132, 134, 138), "Concrete", rot_y_deg=rot_y)
    add_part(model, "Roof", lpos(0, h + 1.0, 0), (w + 0.8, 0.8, d + 0.8), (58, 60, 64), "Slate", rot_y_deg=rot_y)
    add_part(model, "Vent1", lpos(-10, h + 2.4, 0), (3.0, 2.2, 2.4), (125, 126, 128), "Brick", rot_y_deg=rot_y)
    add_part(model, "Vent2", lpos(10, h + 2.4, 0), (3.0, 2.2, 2.4), (125, 126, 128), "Brick", rot_y_deg=rot_y)
    add_part(model, "AntennaMast", lpos(0, h + 4.5, 0), (0.25, 6.5, 0.25), (72, 74, 78), "Metal", rot_y_deg=rot_y)
    add_part(model, "AntennaCross", lpos(0, h + 7.2, 0), (3.6, 0.2, 0.2), (72, 74, 78), "Metal", rot_y_deg=rot_y)

    # Детализированный подъезд с козырьком, опорами, ступеньками и дверью
    add_part(model, "Steps", lpos(0, 0.4, d / 2 + 1.4), (6.0, 0.8, 3.0), (128, 130, 134), "Concrete", rot_y_deg=rot_y)
    add_part(model, "PorchRoof", lpos(0, 6.4, d / 2 + 1.9), (6.8, 0.5, 3.8), (118, 122, 126), "Concrete", rot_y_deg=rot_y)
    add_part(model, "PorchPostL", lpos(-3.0, 3.5, d / 2 + 3.4), (0.35, 5.8, 0.35), (65, 68, 72), "Metal", rot_y_deg=rot_y)
    add_part(model, "PorchPostR", lpos(3.0, 3.5, d / 2 + 3.4), (0.35, 5.8, 0.35), (65, 68, 72), "Metal", rot_y_deg=rot_y)
    add_part(model, "EntranceDoor", lpos(0, 3.2, d / 2 + 0.18), (3.8, 5.2, 0.4), (56, 78, 62), "Metal", rot_y_deg=rot_y)

    for floor in range(1, 5):
        wy = 4.6 + floor * 6.0
        for col in (-16, -9, 9, 16):
            lit = ((floor + abs(col)) % 3 == 0)
            wcol = (245, 212, 128) if lit else (48, 62, 76)
            wmat = "Neon" if lit else "Glass"
            # Оконные рамы, стёкла и подоконники!
            add_part(model, f"WinFrameF_{floor}_{col}", lpos(col, wy, d / 2 + 0.08), (3.8, 3.8, 0.28), (225, 224, 218), "Wood", rot_y_deg=rot_y)
            add_part(model, f"WinF_{floor}_{col}", lpos(col, wy, d / 2 + 0.16), (3.1, 3.1, 0.22), wcol, wmat, rot_y_deg=rot_y)
            add_part(model, f"SillF_{floor}_{col}", lpos(col, wy - 1.9, d / 2 + 0.35), (4.0, 0.25, 0.7), (140, 142, 144), "Concrete", rot_y_deg=rot_y)

            add_part(model, f"WinFrameB_{floor}_{col}", lpos(col, wy, -d / 2 - 0.08), (3.8, 3.8, 0.28), (225, 224, 218), "Wood", rot_y_deg=rot_y)
            add_part(model, f"WinB_{floor}_{col}", lpos(col, wy, -d / 2 - 0.16), (3.1, 3.1, 0.22), wcol, wmat, rot_y_deg=rot_y)

        for bcol in (-12.5, 12.5):
            add_part(model, f"BalFloor_{floor}_{bcol}", lpos(bcol, wy - 2.2, d / 2 + 1.4), (5.8, 0.35, 2.8), (125, 128, 132), "Concrete", rot_y_deg=rot_y)
            add_part(model, f"BalRail_{floor}_{bcol}", lpos(bcol, wy - 1.1, d / 2 + 2.65), (5.6, 1.9, 0.25), (145, 148, 150), "CorrodedMetal", rot_y_deg=rot_y)


def build_street_lamp(parent: ET.Element, name: str, x: float, z: float):
    model = make_item(parent, "Model", name)
    add_part(model, "Base", (x, 0.7, z), (1.3, 1.4, 1.3), (88, 90, 94), "Concrete")
    add_part(model, "Pole", (x, 7.4, z), (0.55, 13.4, 0.55), (68, 72, 76), "Metal")
    add_part(model, "Arm", (x + 1.2, 14.0, z), (2.6, 0.35, 0.35), (68, 72, 76), "Metal")
    add_part(model, "Cap", (x + 2.3, 14.1, z), (1.4, 0.35, 1.0), (55, 58, 62), "Metal")
    bulb = add_part(model, "Bulb", (x + 2.3, 13.75, z), (1.1, 0.45, 0.8), (255, 215, 135), "Neon", can_collide=False)
    add_point_light(bulb, (255, 200, 120), brightness=1.6, rng=46.0)


def build_bench(parent: ET.Element, name: str, x: float, z: float, rot_y: float = 0.0):
    model = make_item(parent, "Model", name)
    rad = math.radians(rot_y)

    def lpos(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
        return (x + lx * math.cos(rad) + lz * math.sin(rad), ly, z - lx * math.sin(rad) + lz * math.cos(rad))

    add_part(model, "Seat", lpos(0, 1.2, 0), (5.8, 0.35, 1.8), (112, 78, 48), "WoodPlanks", rot_y_deg=rot_y)
    add_part(model, "Backrest", lpos(0, 2.2, -0.75), (5.8, 1.1, 0.25), (112, 78, 48), "WoodPlanks", rot_y_deg=rot_y)
    add_part(model, "LegL", lpos(-2.2, 0.6, 0), (0.4, 1.2, 1.5), (45, 48, 52), "Metal", rot_y_deg=rot_y)
    add_part(model, "LegR", lpos(2.2, 0.6, 0), (0.4, 1.2, 1.5), (45, 48, 52), "Metal", rot_y_deg=rot_y)


def build_soviet_car(parent: ET.Element, name: str, x: float, z: float, body_color: tuple[int, int, int], rot_y: float = 0.0, is_police: bool = False):
    """Детализированный советский автомобиль с настоящими цилиндрическими колёсами, дисками, бамперами и стёклами."""
    car = make_item(parent, "Model", name)
    rad = math.radians(rot_y)

    def lpos(lx: float, ly: float, lz: float) -> tuple[float, float, float]:
        return (x + lx * math.cos(rad) + lz * math.sin(rad), ly, z - lx * math.sin(rad) + lz * math.cos(rad))

    # Нижний корпус, бамперы и решётка
    add_part(car, "LowerBody", lpos(0, 1.9, 0), (5.8, 1.8, 11.6), body_color, "Metal", rot_y_deg=rot_y)
    add_part(car, "BumperF", lpos(0, 1.3, -5.95), (6.0, 0.5, 0.45), (195, 198, 202), "Metal", rot_y_deg=rot_y)
    add_part(car, "BumperB", lpos(0, 1.3, 5.95), (6.0, 0.5, 0.45), (195, 198, 202), "Metal", rot_y_deg=rot_y)
    add_part(car, "Grille", lpos(0, 2.0, -5.82), (3.4, 0.9, 0.2), (42, 44, 48), "Metal", rot_y_deg=rot_y)

    # Салон, крыша и стёкла
    add_part(car, "CabinGlass", lpos(0, 3.4, 0.3), (5.0, 1.5, 5.8), (115, 155, 180), "Glass", transparency=0.35, rot_y_deg=rot_y)
    add_part(car, "Roof", lpos(0, 4.25, 0.3), (5.2, 0.35, 5.9), body_color, "Metal", rot_y_deg=rot_y)
    for px in (-2.4, 2.4):
        for pz in (-2.4, 2.9):
            add_part(car, f"Pillar_{px}_{pz}", lpos(px, 3.45, pz), (0.35, 1.5, 0.35), body_color, "Metal", rot_y_deg=rot_y)

    # Фары и задние стоп-сигналы
    add_part(car, "HeadlightL", lpos(-2.1, 2.0, -5.85), (0.9, 0.65, 0.2), (255, 240, 185), "Neon", rot_y_deg=rot_y)
    add_part(car, "HeadlightR", lpos(2.1, 2.0, -5.85), (0.9, 0.65, 0.2), (255, 240, 185), "Neon", rot_y_deg=rot_y)
    add_part(car, "TaillightL", lpos(-2.1, 2.0, 5.85), (1.0, 0.5, 0.2), (215, 38, 38), "Neon", rot_y_deg=rot_y)
    add_part(car, "TaillightR", lpos(2.1, 2.0, 5.85), (1.0, 0.5, 0.2), (215, 38, 38), "Neon", rot_y_deg=rot_y)

    # Настоящие цилиндрические колёса (вдоль оси X) + диски!
    for wx in (-2.85, 2.85):
        for wz in (-3.5, 3.5):
            add_part(car, f"Tire_{wx}_{wz}", lpos(wx, 1.15, wz), (0.75, 2.3, 2.3), (28, 28, 30), "Plastic", rot_y_deg=rot_y, shape=2)
            add_part(car, f"Rim_{wx}_{wz}", lpos(wx + (0.06 if wx > 0 else -0.06), 1.15, wz), (0.76, 1.25, 1.25), (185, 188, 194), "Metal", rot_y_deg=rot_y, shape=2)

    if is_police:
        add_part(car, "BlueStripe", lpos(0, 2.0, 0), (5.92, 0.75, 11.7), (36, 78, 168), "SmoothPlastic", rot_y_deg=rot_y)
        siren = add_part(car, "Siren", lpos(0, 4.65, 0.2), (2.2, 0.55, 0.9), (48, 118, 245), "Neon", rot_y_deg=rot_y)
        add_point_light(siren, (65, 130, 255), brightness=1.2, rng=22.0)


def build_snow_tree(parent: ET.Element, name: str, x: float, z: float):
    model = make_item(parent, "Model", name)
    add_part(model, "Trunk", (x, 4.0, z), (1.3, 8.0, 1.3), (84, 58, 40), "Wood", shape=2)
    add_part(model, "CrownLow", (x, 7.8, z), (8.2, 3.4, 8.2), (44, 78, 52), "Grass")
    add_part(model, "CrownMid", (x, 10.6, z), (6.2, 3.2, 6.2), (52, 88, 58), "Grass")
    add_part(model, "CrownTopSnow", (x, 13.0, z), (4.2, 2.4, 4.2), (218, 226, 234), "Snow")


def add_script_from_file(parent: ET.Element, file_path: Path):
    fname = file_path.name
    if fname.endswith(".server.luau"):
        cls = "Script"
        name = fname[: -len(".server.luau")]
    elif fname.endswith(".client.luau"):
        cls = "LocalScript"
        name = fname[: -len(".client.luau")]
    else:
        cls = "ModuleScript"
        name = fname[: -len(".luau")]

    item = make_item(parent, cls, name)
    p = get_props(item)
    source = file_path.read_text(encoding="utf-8")
    src_el = ET.SubElement(p, "ProtectedString", {"name": "Source"})
    src_el.text = source
    return item


def set_attributes_folder(item: ET.Element, attrs: dict[str, str]):
    folder = make_item(item, "Folder", "_Attrs")
    for k, v in attrs.items():
        sv = make_item(folder, "StringValue", k)
        add_string(get_props(sv), "Value", str(v))


def build_npc(
    parent: ET.Element,
    name: str,
    pos: tuple[float, float, float],
    shirt_color: tuple[int, int, int],
    pants_color: tuple[int, int, int],
    hat_color: tuple[int, int, int] | None,
    attrs: dict[str, str],
    anchored: bool = True,
    rot_y: float = 0.0,
    tag_text: str | None = None,
):
    model = make_item(parent, "Model", name)
    set_attributes_folder(model, attrs)

    x, y, z = pos
    hrp = add_part(model, "HumanoidRootPart", (x, y + 3.0, z), (2, 2, 1), (160, 160, 160), "SmoothPlastic", anchored=anchored, can_collide=False, transparency=1.0, rot_y_deg=rot_y)
    torso = add_part(model, "Torso", (x, y + 3.0, z), (2, 2, 1), shirt_color, "Fabric", anchored=anchored, rot_y_deg=rot_y)
    head = add_part(model, "Head", (x, y + 4.5, z), (1.3, 1.2, 1.3), (235, 200, 170), "SmoothPlastic", anchored=anchored, rot_y_deg=rot_y)
    limb_collide = anchored
    l_arm = add_part(model, "Left Arm", (x - 1.5, y + 3.0, z), (1, 2, 1), shirt_color, "Fabric", anchored=anchored, can_collide=limb_collide, rot_y_deg=rot_y)
    r_arm = add_part(model, "Right Arm", (x + 1.5, y + 3.0, z), (1, 2, 1), shirt_color, "Fabric", anchored=anchored, can_collide=limb_collide, rot_y_deg=rot_y)
    l_leg = add_part(model, "Left Leg", (x - 0.5, y + 1.0, z), (1, 2, 1), pants_color, "Fabric", anchored=anchored, can_collide=limb_collide, rot_y_deg=rot_y)
    r_leg = add_part(model, "Right Leg", (x + 0.5, y + 1.0, z), (1, 2, 1), pants_color, "Fabric", anchored=anchored, can_collide=limb_collide, rot_y_deg=rot_y)

    cap = None
    if hat_color is not None:
        cap = add_part(model, "Cap", (x, y + 5.25, z), (1.5, 0.45, 1.65), hat_color, "Fabric", anchored=anchored, can_collide=False, rot_y_deg=rot_y)

    hum = make_item(model, "Humanoid", "Humanoid")
    hp = get_props(hum)
    add_float(hp, "Health", 100.0)
    add_float(hp, "MaxHealth", 100.0)
    add_float(hp, "WalkSpeed", 15.0)
    add_token(hp, "RigType", 0)
    add_token(hp, "DisplayDistanceType", 2)

    mp = get_props(model)
    pp_ref = ET.SubElement(mp, "Ref", {"name": "PrimaryPart"})
    pp_ref.text = hrp.attrib["referent"]

    if not anchored:
        def bind_motor(p0: ET.Element, p1: ET.Element, cname: str, offset: tuple[float, float, float]):
            m = make_item(p0, "Motor6D", cname)
            mp_el = get_props(m)
            r0 = ET.SubElement(mp_el, "Ref", {"name": "Part0"})
            r0.text = p0.attrib["referent"]
            r1 = ET.SubElement(mp_el, "Ref", {"name": "Part1"})
            r1.text = p1.attrib["referent"]
            add_cframe(mp_el, "C0", offset)
            add_cframe(mp_el, "C1", (0, 0, 0))

        bind_motor(hrp, torso, "RootJoint", (0, 0, 0))
        bind_motor(torso, head, "Neck", (0, 1.5, 0))
        bind_motor(torso, l_arm, "Left Shoulder", (-1.5, 0, 0))
        bind_motor(torso, r_arm, "Right Shoulder", (1.5, 0, 0))
        bind_motor(torso, l_leg, "Left Hip", (-0.5, -2.0, 0))
        bind_motor(torso, r_leg, "Right Hip", (0.5, -2.0, 0))
        if cap is not None:
            bind_motor(head, cap, "CapJoint", (0, 0.75, 0))

    if tag_text:
        bb = make_item(head, "BillboardGui", "NPCTag")
        bp = get_props(bb)
        add_udim2(bp, "Size", 0, 180, 0, 38)
        add_vector3(bp, "StudsOffset", (0, 2.2, 0))
        add_float(bp, "MaxDistance", 55.0)
        add_gui_label(bb, "Label", (0, 0, 0, 0), (1, 0, 1, 0), tag_text, (255, 225, 130), font=19)

    return model


def build_capture_zone(parent: ET.Element, zone_id: str, center: tuple[float, float, float], radius: float):
    model = make_item(parent, "Model", zone_id)
    x, _, z = center
    add_part(
        model,
        "ZonePad",
        (x, 0.16, z),
        (radius * 1.6, 0.25, radius * 1.6),
        (130, 134, 140),
        "Neon",
        can_collide=False,
        transparency=0.68,
    )
    add_part(model, "FlagPole", (x + radius * 0.65, 9.0, z - radius * 0.65), (0.45, 18.0, 0.45), (175, 180, 185), "Metal", shape=2)
    add_part(model, "FlagBanner", (x + radius * 0.65 + 2.5, 15.8, z - radius * 0.65), (4.8, 2.8, 0.25), (140, 144, 150), "Fabric")


def build_world(workspace: ET.Element):
    map_folder = make_item(workspace, "Folder", "Kazan1989Map")
    capture_folder = make_item(workspace, "Folder", "CaptureZones")
    robbery_folder = make_item(workspace, "Folder", "RobberyTargets")
    gym_folder = make_item(workspace, "Folder", "GymInteractables")
    npcs_folder = make_item(workspace, "Folder", "NPCs")

    # 1. Земля, дороги, бордюры, зебра и деревья
    add_part(map_folder, "SnowGround", (0, -2.0, 0), (620, 4.0, 620), (195, 202, 208), "Snow")
    add_part(map_folder, "MainAvenueEW", (0, 0.06, 0), (580, 0.12, 28), (54, 56, 60), "Slate")
    add_part(map_folder, "MainStreetNS", (0, 0.07, 0), (28, 0.12, 580), (54, 56, 60), "Slate")
    add_part(map_folder, "WestStreet", (-135, 0.06, 0), (20, 0.12, 420), (60, 62, 66), "Slate")
    add_part(map_folder, "EastStreet", (175, 0.06, 0), (20, 0.12, 420), (60, 62, 66), "Slate")
    add_part(map_folder, "SouthStreet", (0, 0.06, 125), (440, 0.12, 20), (60, 62, 66), "Slate")
    add_part(map_folder, "NorthStreet", (0, 0.06, -125), (440, 0.12, 20), (60, 62, 66), "Slate")

    for i in range(-260, 261, 24):
        add_part(map_folder, f"DashEW_{i}", (i, 0.13, 0), (10, 0.05, 0.8), (225, 225, 220), "SmoothPlastic", can_collide=False)
        add_part(map_folder, f"DashNS_{i}", (0, 0.13, i), (0.8, 0.05, 10), (225, 225, 220), "SmoothPlastic", can_collide=False)
    for stripe in range(-10, 11, 4):
        add_part(map_folder, f"ZebraN_{stripe}", (stripe, 0.14, -18), (2.2, 0.05, 7), (230, 230, 225), "SmoothPlastic", can_collide=False)
        add_part(map_folder, f"ZebraS_{stripe}", (stripe, 0.14, 18), (2.2, 0.05, 7), (230, 230, 225), "SmoothPlastic", can_collide=False)

    # Периметр ПО-2 с опорными столбами
    add_part(map_folder, "FenceN", (0, 4.5, -295), (594, 9, 1.6), (145, 148, 150), "Concrete")
    add_part(map_folder, "FenceS", (0, 4.5, 295), (594, 9, 1.6), (145, 148, 150), "Concrete")
    add_part(map_folder, "FenceW", (-295, 4.5, 0), (1.6, 9, 594), (145, 148, 150), "Concrete")
    add_part(map_folder, "FenceE", (295, 4.5, 0), (1.6, 9, 594), (145, 148, 150), "Concrete")

    for coord in (-200, -110, -45, 45, 110, 200):
        build_street_lamp(map_folder, f"LampEW_{coord}", coord, -16)
        build_street_lamp(map_folder, f"LampNS_{coord}", 16, coord)

    for idx, (tx, tz) in enumerate([(-24, -148), (24, -148), (-24, -132), (24, -132), (-105, -145), (-185, -145), (-48, 85), (48, 85), (58, -42), (-58, 42), (82, -55)]):
        build_snow_tree(map_folder, f"Tree_{idx}", tx, tz)

    build_soviet_car(map_folder, "Zhiguli_Yard", -118, -80, (185, 58, 48), rot_y=15)
    build_soviet_car(map_folder, "Volga_DK", 38, 102, (42, 44, 48), rot_y=-25)
    build_soviet_car(map_folder, "Moskvich_Market", 64, 90, (72, 128, 152), rot_y=90)
    build_soviet_car(map_folder, "Zhiguli_Teplo", 92, -46, (205, 155, 65), rot_y=-35)

    # ============================================================
    # 2. РАЙОН «УНИВЕРСАМ»: Хрущёвки, Двор, Подвал-качалка, Магазин
    # ============================================================
    build_khrushchevka(map_folder, "Khrushchevka_1", -170, -172, rot_y=0)
    build_khrushchevka(map_folder, "Khrushchevka_2", -90, -172, rot_y=0)
    build_khrushchevka(map_folder, "Khrushchevka_3", -210, -90, rot_y=90)

    add_part(map_folder, "YardPad", (-135, 0.1, -108), (76, 0.2, 68), (88, 90, 94), "Concrete")
    build_bench(map_folder, "YardBench1", -115, -135, 0)
    build_bench(map_folder, "YardBench2", -155, -135, 0)
    add_part(map_folder, "Sandbox", (-122, 0.5, -142), (8, 1.0, 8), (195, 175, 125), "Sand")
    add_part(map_folder, "CarpetRackL", (-168, 3.5, -140), (0.3, 7, 0.3), (90, 92, 95), "Metal")
    add_part(map_folder, "CarpetRackR", (-160, 3.5, -140), (0.3, 7, 0.3), (90, 92, 95), "Metal")
    add_part(map_folder, "CarpetBar", (-164, 6.8, -140), (8.4, 0.25, 0.25), (90, 92, 95), "Metal")
    add_part(map_folder, "SovietCarpet", (-164, 4.8, -140), (6.0, 3.8, 0.2), (148, 52, 48), "Fabric")

    add_part(map_folder, "TurnikL", (-108, 4.0, -96), (0.3, 8, 0.3), (75, 110, 145), "Metal")
    add_part(map_folder, "TurnikR", (-102, 4.0, -96), (0.3, 8, 0.3), (75, 110, 145), "Metal")
    add_part(gym_folder, "Турник во дворе", (-105, 7.8, -96), (6.4, 0.25, 0.25), (185, 190, 195), "Metal")

    # Подвал-качалка с советским плакатом «Все мировые рекорды должны быть наши!» (фото 5!)
    gym = make_item(map_folder, "Model", "PodvalKachalka_Universam")
    add_part(gym, "Floor", (-145, 0.2, -108), (28, 0.4, 24), (84, 82, 80), "Concrete")
    add_part(gym, "WallN", (-145, 5.0, -120), (28, 10, 1.5), (125, 92, 76), "Brick")
    add_part(gym, "WallW", (-159, 5.0, -108), (1.5, 10, 24), (125, 92, 76), "Brick")
    add_part(gym, "WallE", (-131, 5.0, -108), (1.5, 10, 24), (125, 92, 76), "Brick")
    add_part(gym, "WallSL", (-153.5, 5.0, -96), (11, 10, 1.5), (125, 92, 76), "Brick")
    add_part(gym, "WallSR", (-136.5, 5.0, -96), (11, 10, 1.5), (125, 92, 76), "Brick")
    add_part(gym, "DoorHeader", (-145, 8.6, -96), (6.5, 2.8, 1.5), (125, 92, 76), "Brick")
    add_part(gym, "Roof", (-145, 10.3, -108), (30, 0.8, 26), (78, 80, 82), "Concrete")
    gym_lamp = add_part(gym, "GymBulb", (-145, 9.6, -108), (2.2, 0.4, 1.0), (255, 220, 155), "Neon", can_collide=False)
    add_point_light(gym_lamp, (255, 210, 145), brightness=1.9, rng=36.0)
    add_sign(gym, "PodvalSign", (-145, 8.4, -95.0), (12, 2.4, 0.3), (38, 65, 120), "КАЧАЛКА «УНИВЕРСАМ»", face=2, border_color=(220, 225, 235))
    build_records_poster(gym, (-148, 5.6, -119.0), face=2)

    add_part(gym, "BenchPress", (-152, 1.2, -112), (2.2, 1.2, 5.5), (70, 35, 35), "Fabric")
    add_part(gym_folder, "Штанга в качалке", (-152, 2.8, -113), (6.0, 0.25, 0.25), (190, 195, 200), "Metal", shape=2)
    add_part(gym, "PlateL", (-154.5, 2.8, -113), (0.4, 1.8, 1.8), (35, 35, 38), "Metal", shape=2)
    add_part(gym, "PlateR", (-149.5, 2.8, -113), (0.4, 1.8, 1.8), (35, 35, 38), "Metal", shape=2)

    # Магазин «Универсам»
    shop = make_item(map_folder, "Model", "Magazin_Universam")
    add_part(shop, "Floor", (-85, 0.2, -45), (32, 0.4, 22), (165, 165, 160), "Marble")
    add_part(shop, "BackWall", (-85, 6.0, -56), (32, 12, 1.4), (205, 200, 190), "Concrete")
    add_part(shop, "LeftWall", (-101, 6.0, -45), (1.4, 12, 22), (205, 200, 190), "Concrete")
    add_part(shop, "RightWall", (-69, 6.0, -45), (1.4, 12, 22), (205, 200, 190), "Concrete")
    add_part(shop, "FrontGlassL", (-94, 4.5, -34), (12, 9, 0.5), (140, 185, 205), "Glass", transparency=0.45)
    add_part(shop, "FrontGlassR", (-76, 4.5, -34), (12, 9, 0.5), (140, 185, 205), "Glass", transparency=0.45)
    add_part(shop, "Roof", (-85, 12.4, -45), (34, 1.0, 24), (92, 94, 98), "Concrete")
    add_sign(shop, "UniversamSign", (-85, 10.6, -33.5), (22, 3.2, 0.5), (168, 36, 36), "УНИВЕРСАМ • ПРОДУКТЫ", face=2, border_color=(240, 235, 220))
    add_part(shop, "Counter", (-85, 1.8, -48), (18, 3.2, 2.4), (195, 190, 180), "WoodPlanks")
    shop_lamp = add_part(shop, "ShopBulb", (-85, 11.4, -45), (6, 0.4, 1.4), (255, 250, 235), "Neon", can_collide=False)
    add_point_light(shop_lamp, (255, 245, 220), brightness=1.6, rng=38.0)

    reg_uni = add_part(robbery_folder, "Касса Универсама", (-85, 3.9, -48), (2.0, 1.4, 1.6), (72, 82, 76), "Metal")
    set_attributes_folder(reg_uni, {"RobberyKind": "Register"})

    # ============================================================
    # 3. ЦЕНТР: ОСТАНОВКА, КИОСК «СОЮЗПЕЧАТЬ», ТЕЛЕФОННАЯ БУДКА
    # ============================================================
    stop = make_item(map_folder, "Model", "Ostanovka_Centr")
    add_part(stop, "BackWall", (-22, 4.0, -21), (14, 8, 0.8), (150, 154, 158), "Concrete")
    add_part(stop, "SideL", (-29, 4.0, -18), (0.8, 8, 6), (150, 154, 158), "Concrete")
    add_part(stop, "SideR", (-15, 4.0, -18), (0.8, 8, 6), (150, 154, 158), "Concrete")
    add_part(stop, "Roof", (-22, 8.2, -18), (15, 0.7, 7), (95, 100, 105), "Metal")
    add_sign(stop, "StopSign", (-22, 7.0, -14.4), (10, 1.6, 0.3), (42, 92, 165), "ОСТАНОВКА «ЦЕНТР»", face=2)
    build_bench(stop, "StopBench", -22, -18.5, 0)

    add_part(map_folder, "PhoneBooth", (-34, 4.2, -19), (3.2, 8.4, 3.2), (175, 48, 42), "Metal")
    add_part(map_folder, "PhoneGlass", (-34, 4.6, -17.35), (2.2, 5.2, 0.2), (165, 205, 220), "Glass", transparency=0.4)

    kiosk = make_item(map_folder, "Model", "Kiosk_Soyuzpechat")
    add_part(kiosk, "Body", (24, 4.0, -20), (8.5, 8.0, 6.5), (42, 118, 152), "Metal")
    add_part(kiosk, "Roof", (24, 8.3, -20), (9.5, 0.7, 7.5), (210, 212, 215), "Metal")
    add_part(kiosk, "Window", (24, 4.8, -16.6), (4.6, 3.0, 0.3), (175, 215, 230), "Glass", transparency=0.35)
    add_sign(kiosk, "KioskSign", (24, 7.1, -16.5), (7.6, 1.4, 0.3), (205, 48, 48), "СОЮЗПЕЧАТЬ", face=2)

    reg_kiosk = add_part(robbery_folder, "Киоск «Союзпечать»", (24, 3.4, -15.6), (2.4, 1.8, 1.4), (210, 185, 110), "Wood")
    set_attributes_folder(reg_kiosk, {"RobberyKind": "Kiosk"})

    # ============================================================
    # 4. РАЙОН «ТЕПЛОКОНТРОЛЬ» (Штаб, Теплотрасса, Граффити с короной!) + ХОККЕЙНАЯ КОРОБКА
    # ============================================================
    teplo = make_item(map_folder, "Model", "Teplokontrol_HQ")
    add_part(teplo, "Pad", (115, 0.1, -55), (66, 0.2, 34), (82, 84, 88), "Concrete")
    # Цилиндрические трубы теплотрассы на опорах
    add_part(teplo, "Pipe1", (115, 3.8, -64), (72, 2.2, 2.2), (132, 134, 136), "Metal", shape=2)
    add_part(teplo, "Pipe2", (115, 3.8, -60), (72, 2.2, 2.2), (148, 138, 128), "Metal", shape=2)
    for sup_x in (85, 105, 125, 145):
        add_part(teplo, f"PipeSupport_{sup_x}", (sup_x, 1.8, -62), (1.4, 3.6, 6.2), (125, 128, 132), "Concrete")

    # Бетонная стена со знаменитым граффити «ТеплоКонтроль!» (фото 1 и 2!)
    build_teplokontrol_graffiti(teplo, (115, 3.8, -66.5), rot_y=0.0, face=2)
    add_part(teplo, "ShelterRoof", (115, 7.6, -54), (22, 0.6, 12), (95, 98, 102), "CorrodedMetal")
    add_part(teplo, "ShelterPostL", (105, 3.8, -48.5), (0.6, 7.6, 0.6), (65, 68, 72), "Metal")
    add_part(teplo, "ShelterPostR", (125, 3.8, -48.5), (0.6, 7.6, 0.6), (65, 68, 72), "Metal")
    tk_lamp = add_part(teplo, "TKLamp", (115, 7.1, -54), (2.0, 0.35, 1.0), (255, 200, 125), "Neon", can_collide=False)
    add_point_light(tk_lamp, (255, 185, 110), brightness=1.8, rng=34.0)
    add_part(gym_folder, "Турник Теплоконтроля", (128, 5.2, -52), (5.5, 0.25, 0.25), (195, 110, 65), "Metal", shape=2)
    add_part(teplo, "TKPostL", (125.2, 2.6, -52), (0.3, 5.2, 0.3), (75, 78, 82), "Metal")
    add_part(teplo, "TKPostR", (130.8, 2.6, -52), (0.3, 5.2, 0.3), (75, 78, 82), "Metal")

    rink = make_item(map_folder, "Model", "Hockey_Korobka")
    rx, rz = 115.0, -115.0
    add_part(rink, "Ice", (rx, 0.12, rz), (66, 0.24, 46), (175, 212, 230), "Ice")
    add_part(rink, "BoardN", (rx, 2.0, rz - 23.5), (68, 4.0, 1.0), (228, 232, 238), "WoodPlanks")
    add_part(rink, "BoardS", (rx, 2.0, rz + 23.5), (68, 4.0, 1.0), (228, 232, 238), "WoodPlanks")
    add_part(rink, "BoardW_T", (rx - 33.5, 2.0, rz - 14), (1.0, 4.0, 18), (44, 88, 158), "WoodPlanks")
    add_part(rink, "BoardW_B", (rx - 33.5, 2.0, rz + 14), (1.0, 4.0, 18), (44, 88, 158), "WoodPlanks")
    add_part(rink, "BoardE_T", (rx + 33.5, 2.0, rz - 14), (1.0, 4.0, 18), (44, 88, 158), "WoodPlanks")
    add_part(rink, "BoardE_B", (rx + 33.5, 2.0, rz + 14), (1.0, 4.0, 18), (44, 88, 158), "WoodPlanks")
    add_part(rink, "GoalW", (rx - 28, 2.2, rz), (2.2, 4.4, 7.0), (195, 42, 42), "Metal")
    add_part(rink, "GoalE", (rx + 28, 2.2, rz), (2.2, 4.4, 7.0), (195, 42, 42), "Metal")
    build_street_lamp(rink, "RinkLamp1", rx - 35, rz - 25)
    build_street_lamp(rink, "RinkLamp2", rx + 35, rz + 25)

    # ============================================================
    # 5. КОЛХОЗНЫЙ РЫНОК (Юго-Восток)
    # ============================================================
    mkt = make_item(map_folder, "Model", "Kolkhozny_Rynok")
    mx, mz = 115.0, 115.0
    add_part(mkt, "Asphalt", (mx, 0.1, mz), (84, 0.2, 84), (76, 78, 82), "Slate")
    add_sign(mkt, "MarketSign", (mx, 10.5, mz - 40), (26, 4.0, 0.6), (48, 108, 62), "КОЛХОЗНЫЙ РЫНОК", face=5, border_color=(240, 225, 165))
    add_part(mkt, "GateL", (mx - 12, 5.5, mz - 40), (1.5, 11, 1.5), (90, 92, 95), "Metal")
    add_part(mkt, "GateR", (mx + 12, 5.5, mz - 40), (1.5, 11, 1.5), (90, 92, 95), "Metal")

    for idx, sx in enumerate((mx - 24, mx + 24)):
        for jdx, sz in enumerate((mz - 16, mz + 16)):
            sn = f"Stall_{idx}_{jdx}"
            add_part(mkt, sn + "_Table", (sx, 1.6, sz), (16, 3.2, 4.5), (138, 96, 56), "WoodPlanks")
            add_part(mkt, sn + "_Roof", (sx, 6.8, sz), (17.5, 0.5, 7.5), (175, 145, 78) if (idx + jdx) % 2 == 0 else (68, 118, 165), "Fabric")
            add_part(mkt, sn + "_PostL", (sx - 7.5, 3.4, sz - 2.5), (0.5, 6.8, 0.5), (72, 74, 78), "Metal")
            add_part(mkt, sn + "_PostR", (sx + 7.5, 3.4, sz - 2.5), (0.5, 6.8, 0.5), (72, 74, 78), "Metal")
            add_part(mkt, sn + "_Crate", (sx - 4, 3.9, sz), (2.2, 1.4, 2.2), (162, 122, 68), "Wood")

    add_part(mkt, "MarketOffice", (mx, 4.5, mz + 34), (16, 9, 10), (142, 138, 130), "Brick")
    reg_mkt = add_part(robbery_folder, "Касса Рынка", (mx, 3.2, mz + 28.5), (2.4, 1.8, 1.4), (72, 92, 74), "Metal")
    set_attributes_folder(reg_mkt, {"RobberyKind": "Register"})

    build_npc(robbery_folder, "Торгаш Семён", (mx - 24, 0.2, mz - 12), (112, 84, 52), (55, 58, 62), (72, 68, 64), {"NPCRole": "Merchant", "RobberyKind": "Merchant"}, tag_text="Кооператор [E] Трясануть")
    build_npc(robbery_folder, "Фарцовщик Гена", (mx + 24, 0.2, mz - 12), (68, 96, 132), (48, 50, 56), (42, 42, 46), {"NPCRole": "Merchant", "RobberyKind": "Merchant"}, tag_text="Фарцовщик [E] Трясануть")
    build_npc(robbery_folder, "Мясник Рашид", (mx - 24, 0.2, mz + 20), (145, 72, 65), (50, 50, 54), (210, 210, 210), {"NPCRole": "Merchant", "RobberyKind": "Merchant"}, tag_text="Торгаш [E] Трясануть")

    # ============================================================
    # 6. ДК «ЮНОСТЬ» И ШКОЛА №15 (Юг-Центр)
    # ============================================================
    dk = make_item(map_folder, "Model", "DK_Yunost_Shkola")
    dx, dz = 0.0, 132.0
    add_part(dk, "Floor", (dx, 0.3, dz), (58, 0.6, 40), (168, 155, 135), "Marble")
    add_part(dk, "BackWall", (dx, 9.0, dz + 20), (58, 18, 1.8), (195, 178, 148), "Brick")
    add_part(dk, "LeftWall", (dx - 29, 9.0, dz), (1.8, 18, 40), (195, 178, 148), "Brick")
    add_part(dk, "RightWall", (dx + 29, 9.0, dz), (1.8, 18, 40), (195, 178, 148), "Brick")
    add_part(dk, "FrontL", (dx - 19, 9.0, dz - 20), (20, 18, 1.8), (195, 178, 148), "Brick")
    add_part(dk, "FrontR", (dx + 19, 9.0, dz - 20), (20, 18, 1.8), (195, 178, 148), "Brick")
    add_part(dk, "FrontTop", (dx, 14.0, dz - 20), (18, 8, 1.8), (195, 178, 148), "Brick")
    add_part(dk, "Roof", (dx, 18.5, dz), (60, 1.0, 42), (96, 62, 54), "Concrete")
    add_part(dk, "Porch", (dx, 0.6, dz - 24), (24, 1.2, 8), (145, 145, 145), "Concrete")
    for cx_col in (-8, -4, 4, 8):
        add_part(dk, f"Col_{cx_col}", (dx + cx_col, 9.0, dz - 26), (1.4, 16, 1.4), (225, 222, 215), "Marble", shape=2)
    add_sign(dk, "DKSign", (dx, 15.2, dz - 21.1), (26, 3.6, 0.5), (145, 42, 48), "ДК «ЮНОСТЬ» • ДИСКОТЕКА • ШКОЛА", face=5, border_color=(245, 225, 165))
    add_part(dk, "Stage", (dx, 1.4, dz + 13), (34, 2.2, 10), (112, 68, 42), "WoodPlanks")
    disco_l = add_part(dk, "DiscoLight1", (dx - 8, 16.5, dz), (1.5, 1.5, 1.5), (210, 95, 225), "Neon", can_collide=False)
    add_point_light(disco_l, (200, 110, 235), brightness=1.7, rng=44.0)
    disco_r = add_part(dk, "DiscoLight2", (dx + 8, 16.5, dz), (1.5, 1.5, 1.5), (90, 195, 245), "Neon", can_collide=False)
    add_point_light(disco_r, (95, 195, 250), brightness=1.7, rng=44.0)

    reg_dk = add_part(robbery_folder, "Касса ДК «Юность»", (dx - 16, 2.2, dz - 14), (3.0, 2.2, 2.0), (128, 86, 48), "Wood")
    set_attributes_folder(reg_dk, {"RobberyKind": "Register"})

    # ============================================================
    # 7. ГАРАЖНЫЙ КООПЕРАТИВ (База «Хади-Такташ», Восток)
    # ============================================================
    gar = make_item(map_folder, "Model", "Garazhi_HadiTaktash")
    gx, gz = 228.0, 15.0
    add_part(gar, "Yard", (gx - 8, 0.1, gz), (68, 0.2, 120), (80, 82, 84), "Slate")
    for idx, offset_z in enumerate((-42, -24, -6, 12, 30, 48)):
        gcol = (58, 108, 68) if idx % 2 == 0 else (68, 92, 118)
        if offset_z != 12:
            add_part(gar, f"GarageBody_{idx}", (gx + 14, 5.0, gz + offset_z), (18, 10, 16), (135, 138, 140), "Brick")
            add_part(gar, f"GarageGate_{idx}", (gx + 4.8, 4.5, gz + offset_z), (0.6, 8.6, 13), gcol, "CorrodedMetal")
        else:
            add_part(gar, "HadiFloor", (gx + 14, 0.25, gz + offset_z), (18, 0.4, 16), (92, 94, 96), "Concrete")
            add_part(gar, "HadiBack", (gx + 22.5, 5.0, gz + offset_z), (1.2, 10, 16), (135, 138, 140), "Brick")
            add_part(gar, "HadiSideN", (gx + 14, 5.0, gz + offset_z - 7.5), (18, 10, 1.2), (135, 138, 140), "Brick")
            add_part(gar, "HadiSideS", (gx + 14, 5.0, gz + offset_z + 7.5), (18, 10, 1.2), (135, 138, 140), "Brick")
            add_part(gar, "HadiRoof", (gx + 14, 10.2, gz + offset_z), (19, 0.8, 17), (72, 74, 78), "CorrodedMetal")
            add_part(gar, "HadiTable", (gx + 18, 1.5, gz + offset_z - 3), (3.5, 3.0, 5.0), (125, 88, 52), "WoodPlanks")
            add_part(gym_folder, "Гантели Хади-Такташ", (gx + 18, 3.3, gz + offset_z + 4), (3.0, 0.6, 1.2), (65, 68, 72), "Metal")
            add_sign(gar, "HadiSign", (gx + 4.7, 9.0, gz + offset_z), (0.4, 2.2, 12), (48, 115, 62), "ГАРАЖИ «ХАДИ-ТАКТАШ»", face=3)
            hq_lamp = add_part(gar, "HadiLamp", (gx + 14, 9.5, gz + offset_z), (1.8, 0.4, 1.8), (255, 220, 140), "Neon", can_collide=False)
            add_point_light(hq_lamp, (255, 210, 130), brightness=1.8, rng=38.0)

    for idx, offset_z in enumerate((-36, -12, 24, 46)):
        add_part(gar, f"GarageOpp_{idx}", (gx - 28, 5.0, gz + offset_z), (16, 10, 16), (120, 124, 128), "CorrodedMetal")

    # ============================================================
    # 8. ПРОМЗОНА / «КОМНАТА ОБРАЗЦОВОГО БЫТА» (База «Дом Быта», Юго-Запад)
    # ============================================================
    ind = make_item(map_folder, "Model", "Promzona_DomByta")
    ix, iz = -170.0, 135.0
    add_part(ind, "Yard", (ix, 0.1, iz), (86, 0.2, 86), (72, 74, 78), "Slate")
    add_part(ind, "Floor", (ix - 12, 0.25, iz + 12), (34, 0.4, 28), (92, 90, 88), "Concrete")
    add_part(ind, "WallN", (ix - 12, 6.0, iz - 2), (34, 12, 1.5), (138, 68, 58), "Brick")
    add_part(ind, "WallS", (ix - 12, 6.0, iz + 26), (34, 12, 1.5), (138, 68, 58), "Brick")
    add_part(ind, "WallW", (ix - 29, 6.0, iz + 12), (1.5, 12, 28), (138, 68, 58), "Brick")
    add_part(ind, "WallET", (ix + 5, 6.0, iz + 2), (1.5, 12, 8), (138, 68, 58), "Brick")
    add_part(ind, "WallEB", (ix + 5, 6.0, iz + 22), (1.5, 12, 8), (138, 68, 58), "Brick")
    add_part(ind, "Roof", (ix - 12, 12.4, iz + 12), (36, 0.8, 30), (65, 66, 70), "CorrodedMetal")
    # Табличка «КОМНАТА ОБРАЗЦОВОГО БЫТА» (фото 3!) прямо на входе
    build_obraztsovy_byt_plaque(ind, (ix + 5.9, 9.6, iz + 12), face=0)
    add_part(gym_folder, "Гиря Дома Быта", (ix - 18, 1.2, iz + 20), (1.5, 1.5, 1.5), (42, 44, 48), "Metal")
    add_part(ind, "Chimney", (ix - 24, 22.0, iz + 22), (5.5, 44.0, 5.5), (132, 68, 58), "Brick", shape=2)
    db_lamp = add_part(ind, "DomBytaLamp", (ix - 12, 11.4, iz + 12), (2, 0.4, 2), (255, 215, 145), "Neon", can_collide=False)
    add_point_light(db_lamp, (255, 200, 130), brightness=1.7, rng=38.0)

    # Фургон ГАЗ с дефицитом и цилиндрическими колёсами
    truck = make_item(robbery_folder, "Model", "Фургон с дефицитом")
    set_attributes_folder(truck, {"RobberyKind": "Truck"})
    add_part(truck, "Cab", (ix + 24, 3.5, iz - 21), (7.5, 5.5, 6.0), (74, 104, 122), "Metal")
    add_part(truck, "CabGlass", (ix + 24, 4.4, iz - 24.1), (6.4, 2.0, 0.2), (135, 185, 205), "Glass", transparency=0.35)
    cargo = add_part(truck, "InteractPart", (ix + 24, 4.4, iz - 12), (8.2, 7.2, 12.0), (112, 118, 92), "WoodPlanks")
    for wx in (ix + 20.1, ix + 27.9):
        for wz in (iz - 21, iz - 9):
            add_part(truck, f"Wheel_{wx}_{wz}", (wx, 1.4, wz), (1.0, 2.8, 2.8), (28, 28, 30), "Plastic", shape=2)
    t_ref = ET.SubElement(get_props(truck), "Ref", {"name": "PrimaryPart"})
    t_ref.text = cargo.attrib["referent"]

    # ============================================================
    # 9. ОТДЕЛЕНИЕ МИЛИЦИИ № 5 (МВД СССР) И СКВЕР (Север)
    # ============================================================
    rovd = make_item(map_folder, "Model", "OM5_Militsiya")
    px, pz = 0.0, -195.0
    add_part(rovd, "Body", (px, 7.0, pz), (36, 14, 22), (205, 205, 198), "Concrete")
    add_part(rovd, "Roof", (px, 14.4, pz), (38, 0.9, 24), (82, 86, 92), "Slate")
    add_part(rovd, "BlueStripe", (px, 4.5, pz + 11.15), (36.2, 1.6, 0.3), (38, 78, 165), "SmoothPlastic")
    add_part(rovd, "Door", (px, 3.2, pz + 11.1), (4.6, 6.2, 0.4), (58, 72, 92), "Metal")
    # Фирменная табличка «МИНИСТЕРСТВО ВНУТРЕННИХ ДЕЛ СССР • ОТДЕЛЕНИЕ МИЛИЦИИ № 5» (фото 4!)
    build_om5_plaque(rovd, (px, 10.6, pz + 11.2), face=2)
    build_soviet_car(rovd, "UAZ_Patrol", px + 14, pz + 20, (225, 225, 145), rot_y=-12, is_police=True)

    add_part(map_folder, "SquarePad", (0, 0.1, -145), (36, 0.2, 30), (145, 148, 152), "Cobblestone")
    add_part(map_folder, "MonumentBase", (0, 1.5, -152), (6, 3, 6), (112, 114, 118), "Granite")
    add_part(map_folder, "MonumentObelisk", (0, 8.0, -152), (2.4, 11, 2.4), (158, 160, 164), "Granite")
    build_bench(map_folder, "SquareBenchL", -12, -145, 90)
    build_bench(map_folder, "SquareBenchR", 12, -145, -90)

    # ============================================================
    # 10. ЗОНЫ ЗАХВАТА И SPAWN LOCATIONS
    # ============================================================
    build_capture_zone(capture_folder, "Market", (115, 1, 115), 26)
    build_capture_zone(capture_folder, "UniversamShop", (-85, 1, -28), 22)
    build_capture_zone(capture_folder, "HockeyRink", (115, 1, -115), 25)
    build_capture_zone(capture_folder, "SchoolDK", (0, 1, 88), 24)
    build_capture_zone(capture_folder, "BusStop", (0, 1, 0), 20)

    spawns = [
        ("Spawn_None", (0, 0.5, -145), "Medium stone grey", True),
        ("Spawn_Teplokontrol", (115, 0.5, -52), "Bright orange", False),
        ("Spawn_Universam", (-145, 0.5, -108), "Steel blue", False),
        ("Spawn_HadiTaktash", (220, 0.5, 15), "Earth green", False),
        ("Spawn_DomByta", (-180, 0.5, 147), "Crimson", False),
    ]
    for s_name, s_pos, bc_name, neutral in spawns:
        sp = make_item(map_folder, "SpawnLocation", s_name)
        p = get_props(sp)
        add_bool(p, "Anchored", True)
        add_bool(p, "CanCollide", False)
        add_float(p, "Transparency", 1.0)
        add_vector3(p, "Size", (8, 1, 8))
        add_cframe(p, "CFrame", s_pos)
        add_bool(p, "Neutral", neutral)
        add_bool(p, "AllowTeamChangeOnTouch", False)
        add_int(p, "Duration", 0)
        bc = ET.SubElement(p, "BrickColor", {"name": "TeamColor"})
        bc.text = str(BRICK_COLORS[bc_name])

    # ============================================================
    # 11. NPC: БАРЫГИ, СТАРШИЕ БАНД И ПАТРУЛЬ ОМ № 5
    # ============================================================
    build_npc(npcs_folder, "Барыга_Теплоконтроль", (105, 0.2, -56), (78, 62, 54), (40, 42, 46), (38, 38, 42), {"NPCRole": "Dealer"}, tag_text="Барыга [E] Арсенал / Общак")
    build_npc(npcs_folder, "Барыга_Универсам", (-138, 0.4, -112), (65, 68, 72), (40, 42, 46), (35, 35, 38), {"NPCRole": "Dealer"}, tag_text="Барыга [E] Арсенал / Общак")
    build_npc(npcs_folder, "Барыга_Хади", (241, 0.45, 25), (65, 68, 72), (40, 42, 46), (35, 35, 38), {"NPCRole": "Dealer"}, tag_text="Барыга [E] Арсенал / Общак")
    build_npc(npcs_folder, "Барыга_ДомБыта", (-176, 0.45, 154), (65, 68, 72), (40, 42, 46), (35, 35, 38), {"NPCRole": "Dealer"}, tag_text="Барыга [E] Арсенал / Общак")
    build_npc(npcs_folder, "Барыга_Центр", (-12, 0.2, -138), (78, 72, 65), (40, 42, 46), (35, 35, 38), {"NPCRole": "Dealer"}, tag_text="Барыга [E] Арсенал / Общак")

    build_npc(npcs_folder, "Старший_Теплоконтроль", (120, 0.2, -48), (205, 72, 38), (38, 42, 48), (155, 48, 28), {"NPCRole": "Recruiter", "GangId": "Teplokontrol"}, tag_text="Старший Теплоконтроля [E]")
    build_npc(npcs_folder, "Старший_Универсам", (-145, 0.4, -100), (48, 96, 168), (38, 42, 48), (42, 52, 68), {"NPCRole": "Recruiter", "GangId": "Universam"}, tag_text="Старший Универсама [E]")
    build_npc(npcs_folder, "Старший_Хади", (215, 0.2, 27), (56, 128, 72), (38, 42, 48), (48, 68, 48), {"NPCRole": "Recruiter", "GangId": "HadiTaktash"}, tag_text="Старший Хади-Такташ [E]")
    build_npc(npcs_folder, "Старший_ДомБыта", (-162, 0.4, 145), (168, 52, 68), (38, 42, 48), (68, 42, 42), {"NPCRole": "Recruiter", "GangId": "DomByta"}, tag_text="Старший Дома Быта [E]")

    build_npc(npcs_folder, "Милиционер_1", (-8, 0.2, -175), (42, 56, 86), (34, 44, 68), (42, 56, 86), {"NPCRole": "Police"}, anchored=False, tag_text="Патруль ОМ № 5")
    build_npc(npcs_folder, "Милиционер_2", (14, 0.2, -165), (42, 56, 86), (34, 44, 68), (42, 56, 86), {"NPCRole": "Police"}, anchored=False, tag_text="Патруль ОМ № 5")
    build_npc(npcs_folder, "Милиционер_3", (-12, 0.2, -14), (42, 56, 86), (34, 44, 68), (42, 56, 86), {"NPCRole": "Police"}, anchored=False, tag_text="Постовой ОМ № 5")


def build_place():
    root = ET.Element(
        "roblox",
        {
            "xmlns:xmime": "http://www.w3.org/2005/05/xmlmime",
            "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
            "xsi:noNamespaceSchemaLocation": "http://www.roblox.com/roblox.xsd",
            "version": "4",
        },
    )
    ET.SubElement(root, "External").text = "null"
    ET.SubElement(root, "External").text = "nil"

    # 1. Workspace
    ws = make_item(root, "Workspace", "Workspace")
    build_world(ws)

    # 2. Lighting (реалистичное освещение Future + Atmosphere + Bloom + ColorCorrection)
    lighting = make_item(root, "Lighting", "Lighting")
    lp = get_props(lighting)
    add_token(lp, "Technology", 4)  # Future — реалистичные тени и свет от фар и фонарей!
    add_float(lp, "ClockTime", 16.4)
    add_float(lp, "Brightness", 1.8)
    add_color3(lp, "Ambient", (82, 88, 102))
    add_color3(lp, "OutdoorAmbient", (112, 118, 130))
    add_bool(lp, "GlobalShadows", True)

    atmo = make_item(lighting, "Atmosphere", "WinterHaze")
    ap = get_props(atmo)
    add_float(ap, "Density", 0.32)
    add_float(ap, "Offset", 0.15)
    add_color3(ap, "Color", (175, 185, 198))
    add_color3(ap, "Decay", (135, 145, 160))
    add_float(ap, "Glare", 0.1)
    add_float(ap, "Haze", 1.8)

    bloom = make_item(lighting, "BloomEffect", "LampBloom")
    bp = get_props(bloom)
    add_bool(bp, "Enabled", True)
    add_float(bp, "Intensity", 0.45)
    add_float(bp, "Size", 22.0)
    add_float(bp, "Threshold", 1.2)

    cc = make_item(lighting, "ColorCorrectionEffect", "Film1989")
    cp = get_props(cc)
    add_bool(cp, "Enabled", True)
    add_float(cp, "Saturation", -0.14)
    add_float(cp, "Contrast", 0.12)
    add_color3(cp, "TintColor", (248, 244, 236))

    # 3. ReplicatedStorage -> Shared
    rep = make_item(root, "ReplicatedStorage", "ReplicatedStorage")
    shared_folder = make_item(rep, "Folder", "Shared")
    for f in sorted((SRC_DIR / "ReplicatedStorage" / "Shared").glob("*.luau")):
        add_script_from_file(shared_folder, f)

    # 4. ServerScriptService -> Server
    sss = make_item(root, "ServerScriptService", "ServerScriptService")
    server_folder = make_item(sss, "Folder", "Server")
    for f in sorted((SRC_DIR / "ServerScriptService" / "Server").glob("*.luau")):
        add_script_from_file(server_folder, f)

    # 5. StarterPlayer -> StarterPlayerScripts -> Client
    sp = make_item(root, "StarterPlayer", "StarterPlayer")
    sps = make_item(sp, "StarterPlayerScripts", "StarterPlayerScripts")
    client_folder = make_item(sps, "Folder", "Client")
    for f in sorted((SRC_DIR / "StarterPlayer" / "StarterPlayerScripts" / "Client").glob("*.luau")):
        add_script_from_file(client_folder, f)

    # 6. Teams, StarterGui, StarterPack
    make_item(root, "Teams", "Teams")
    make_item(root, "StarterGui", "StarterGui")
    make_item(root, "StarterPack", "StarterPack")

    # 7. SoundService -> GameAudio (слоты для пользовательской озвучки/звуков)
    ss = make_item(root, "SoundService", "SoundService")
    audio_folder = make_item(ss, "Folder", "GameAudio")
    for s_name, vol in [("IntroTheme", 0.5), ("VoiceClip", 0.8), ("PunchHit", 0.7), ("GunPM", 0.7), ("GunAK", 0.65), ("GunShotgun", 0.8), ("CashLoot", 0.7)]:
        snd = make_item(audio_folder, "Sound", s_name)
        sdp = get_props(snd)
        add_float(sdp, "Volume", vol)
        add_string(sdp, "SoundId", "")

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(OUTPUT_FILE, encoding="utf-8", xml_declaration=False)
    print(f"Generated {OUTPUT_FILE} ({OUTPUT_FILE.stat().st_size} bytes)")
    validate_place(OUTPUT_FILE)


def validate_place(path: Path):
    tree = ET.parse(path)
    root = tree.getroot()
    refs: set[str] = set()
    dups = 0
    scripts: list[tuple[str, str, int]] = []
    parts = 0
    for item in root.iter("Item"):
        r = item.attrib.get("referent")
        if r in refs:
            dups += 1
        if r:
            refs.add(r)
        cls = item.attrib.get("class")
        if cls in ("Script", "LocalScript", "ModuleScript"):
            nm = item.find("./Properties/string[@name='Name']").text
            src = item.find("./Properties/ProtectedString[@name='Source']").text
            scripts.append((cls, nm or "", len(src or "")))
        elif cls == "Part":
            parts += 1
    missing = [el.text for el in root.iter("Ref") if el.text and el.text not in refs]
    print(f"Validated: Items={len(refs)}, DuplicateRefs={dups}, MissingRefs={len(missing)}, Parts={parts}, Scripts={len(scripts)}")
    for cls, nm, chars in scripts:
        print(f"  - {cls}: {nm} ({chars} chars)")
    assert dups == 0, f"Duplicate refs: {dups}"
    assert len(missing) == 0, f"Missing refs: {missing}"
    assert len(scripts) == 16, f"Expected 16 scripts, got {len(scripts)}"
    print("VALIDATION PASSED")


if __name__ == "__main__":
    build_place()
