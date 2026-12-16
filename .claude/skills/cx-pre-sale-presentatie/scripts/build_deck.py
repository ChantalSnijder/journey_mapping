"""Bouwt het pre-sale journey mapping deck op de Digital Power template (versie 2)."""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SRC = "/workspace/journey_mapping/docs/presentatie/pre-sale-journey-mapping.pptx"
VIS = "/workspace/journey_mapping/docs/visualisatie/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-workspace-journey-mapping/4817b40b-3e1f-531a-9dee-251be26bc9df/scratchpad/out/deck.pptx"

# Digital Power kleuren (uit het thema en de visuals)
G800 = RGBColor(0x04, 0x43, 0x18)
ORANGE = RGBColor(0xFF, 0x7A, 0x00)
LIME = RGBColor(0xBF, 0xFF, 0x3F)
INK = RGBColor(0x11, 0x27, 0x1A)
MUTED = RGBColor(0x50, 0x56, 0x4F)
GREY = RGBColor(0xE6, 0xEB, 0xE4)
GREYGREEN = RGBColor(0x82, 0x8C, 0x80)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHTG = RGBColor(0xD5, 0xEB, 0xCB)

S_ICONS = "/workspace/journey_mapping/.claude/skills/cx-pre-sale-presentatie/assets/icons/"
S_IC2 = "/workspace/journey_mapping/.claude/skills/cx-pre-sale-presentatie/assets/icons/"
CH1 = "Klantcase"
CH2 = "Werken in klantreizen"
CH3 = "JDM als context, AI als versneller"
CH4 = "Plan van aanpak"
CHAPTERS = [
    (CH1, "Uitdaging, oplossing, resultaat en relevantie"),
    (CH2, "Van funnels naar journeys, en de stappen die we zetten"),
    (CH3, "Samen de optimisation engine"),
    (CH4, "Aanpak in drie fasen en overdracht"),
]

prs = Presentation(SRC)

# Verwijder alle oude slides (de layouts en masters blijven behouden)
sld_ids = prs.slides._sldIdLst
for sld in list(sld_ids):
    prs.part.drop_rel(sld.rId)
    sld_ids.remove(sld)

L_TITLE = prs.slide_layouts[1]      # Titel slide - DiP groen
L_CONTENT = prs.slide_layouts[42]   # Lege slide met titel


def fill_tf(tf, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, ml=0.05, mt=0.03):
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(ml)
    tf.margin_top = tf.margin_bottom = Inches(mt)
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = p.get("a", align)
        if "sa" in p:
            para.space_after = Pt(p["sa"])
        run = para.add_run()
        run.text = p["t"]
        f = run.font
        f.size = Pt(p.get("s", 18))
        f.bold = p.get("b", False)
        f.italic = p.get("i", False)
        f.color.rgb = p.get("c", INK)


def box(slide, x, y, w, h, fill=GREY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08,
        line=None, line_w=1.5):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    return shp


def card(slide, x, y, w, h, paras, fill=GREY, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT,
         ml=0.25, mt=0.2, radius=0.08, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, line_w=1.5):
    shp = box(slide, x, y, w, h, fill=fill, radius=radius, line=line, shape=shape, line_w=line_w)
    fill_tf(shp.text_frame, paras, align=align, anchor=anchor, ml=ml, mt=mt)
    return shp


def text(slide, x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    fill_tf(tb.text_frame, paras, align=align, anchor=anchor, ml=0.0, mt=0.0)
    return tb


def content(title, subtitle, title_size=36):
    s = prs.slides.add_slide(L_CONTENT)
    s.shapes.title.text_frame.text = title
    for r in s.shapes.title.text_frame.paragraphs[0].runs:
        r.font.size = Pt(title_size)
    for ph in list(s.placeholders):
        if ph.placeholder_format.idx == 11:
            if subtitle:
                ph.text_frame.text = subtitle
            else:
                ph._element.getparent().remove(ph._element)
    return s


def picture(slide, path, x, y, w=None, h=None):
    kw = {}
    if w is not None:
        kw["width"] = Inches(w)
    if h is not None:
        kw["height"] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)


def agenda_slide(title, subtitle, active=None):
    """Agenda met de huidige positie gemarkeerd (active = index van het hoofdstuk)."""
    s = content(title, subtitle)
    for i, (t, d) in enumerate(CHAPTERS):
        y = 2.35 + i * 1.1
        hi = (i == active)
        box(s, 0.92, y, 10.5, 0.9, fill=G800 if hi else GREY, radius=0.08)
        box(s, 1.17, y + 0.2, 0.5, 0.5, fill=ORANGE if hi else G800, shape=MSO_SHAPE.OVAL)
        fill_tf(s.shapes[-1].text_frame, [{"t": str(i + 1), "s": 15, "b": True, "c": WHITE, "a": PP_ALIGN.CENTER}],
                anchor=MSO_ANCHOR.MIDDLE, ml=0, mt=0)
        text(s, 2.0, y + 0.13, 9.0, 0.42, [{"t": t, "s": 22, "b": True, "c": WHITE if hi else INK}])
        text(s, 2.0, y + 0.52, 9.0, 0.33, [{"t": d, "s": 14, "c": LIME if hi else MUTED}])
    return s


# ---------------------------------------------------------------- 1. Titel
s = prs.slides.add_slide(L_TITLE)
for ph in s.placeholders:
    idx = ph.placeholder_format.idx
    if idx == 0:
        ph.text_frame.text = "Pre-sale digital journey mapping"
    elif idx == 10:
        ph.text_frame.text = "Van klantreis naar datagedreven optimalisatie"

# ---------------------------------------------------------------- 2. Agenda
agenda_slide("Agenda", "Overzicht")

# ------------------------------------------------ Tussenslide: hoofdstuk 1
agenda_slide(CH1, None, active=0)

# ---------------------------------------------------- Hoofdstuk 1: Klantcase
s = content("Veel data, weinig inzichten", CH1)
card(s, 0.92, 2.45, 5.5, 2.9, [{"t": "Wat ze wisten", "s": 14, "b": True, "c": ORANGE, "sa": 8},
                               {"t": "Met Adobe Analytics wisten de marketeers wat er waar en wanneer gebeurde.", "s": 22, "b": True, "c": INK}],
     fill=GREY, ml=0.35, mt=0.35)
card(s, 6.92, 2.45, 5.5, 2.9, [{"t": "Wat ze niet wisten", "s": 14, "b": True, "c": LIME, "sa": 8},
                               {"t": "Bij een drop-off wisten ze niet waarom klanten uitvielen.", "s": 22, "b": True, "c": WHITE}],
     fill=G800, ml=0.35, mt=0.35)
text(s, 0.92, 5.7, 10.4, 0.8, [{"t": "Klant K is een telecomorganisatie met ruim 9.000 medewerkers. Ze hebben heel veel bronnen: veel data, weinig inzichten.", "s": 16, "c": MUTED}])

s = content("Eén dataset, één reis", CH1)
steps = [
    ("Adobe Analytics", "Wat, waar en wanneer", GREY, INK, MUTED),
    ("Mopinion surveydata", "Waarom klanten uitvielen", GREY, INK, MUTED),
    ("Eén dataset", "Gekoppeld via ID's die overeenkomen", G800, WHITE, LIGHTG),
    ("Power BI", "Voor iedereen toegankelijk", ORANGE, WHITE, WHITE),
]
bw, gap = 2.4, 0.65
x0 = (13.333 - (4 * bw + 3 * gap)) / 2
for i, (t1, t2, f, c1, c2) in enumerate(steps):
    x = x0 + i * (bw + gap)
    card(s, x, 2.55, bw, 2.0, [{"t": t1, "s": 18, "b": True, "c": c1, "sa": 6},
                               {"t": t2, "s": 14, "c": c2}],
         fill=f, anchor=MSO_ANCHOR.MIDDLE, ml=0.22)
    if i < 3:
        box(s, x + bw + 0.12, 3.35, gap - 0.24, 0.4, fill=GREYGREEN, shape=MSO_SHAPE.RIGHT_ARROW)
pills = ["Journey data model", "ID's die overeenkomen", "Power BI voor iedereen"]
pw = 3.4
for i, p_ in enumerate(pills):
    x = x0 + i * (pw + 0.35)
    card(s, x, 5.25, pw, 0.95, [{"t": p_, "s": 15, "b": True, "c": G800, "a": PP_ALIGN.CENTER}],
         fill=None, line=G800, anchor=MSO_ANCHOR.MIDDLE, radius=0.5)

s = content("CES +38%, A/B-winrate +28%", CH1)
card(s, 0.92, 2.45, 5.5, 2.3, [{"t": "+38%", "s": 80, "b": True, "c": LIME, "sa": 0},
                               {"t": "CES tussen 2023 en 2024", "s": 20, "c": WHITE}],
     fill=G800, anchor=MSO_ANCHOR.MIDDLE, ml=0.4)
card(s, 6.92, 2.45, 5.5, 2.3, [{"t": "+28%", "s": 80, "b": True, "c": G800, "sa": 0},
                               {"t": "winrate van A/B-tests op alle KPI's", "s": 20, "c": INK}],
     fill=GREY, anchor=MSO_ANCHOR.MIDDLE, ml=0.4)
chips = ["KPI's verklaard", "Gerichte oplossingen", "Data voor iedereen", "Minder afhankelijk van analisten"]
cw = 2.7
cg = (11.5 - len(chips) * cw) / (len(chips) - 1)
for i, c_ in enumerate(chips):
    x = 0.92 + i * (cw + cg)
    card(s, x, 5.1, cw, 0.9, [{"t": c_, "s": 13, "b": True, "c": G800, "a": PP_ALIGN.CENTER}],
         fill=None, line=ORANGE, anchor=MSO_ANCHOR.MIDDLE, radius=0.5, line_w=2)

s = content("Herkenbaar?", CH1)
rel = [("Funnels optimaliseren", S_ICONS + "sf-target-goal-t.png"),
       ("Weten waarom klanten afhaken", S_IC2 + "sf-lightbulb-didyouknow-t.png"),
       ("Herkenbaar voor jullie", S_ICONS + "sf-persona-t.png")]
for i, (r, ico) in enumerate(rel):
    x = 0.92 + i * 3.95
    card(s, x, 2.45, 3.6, 3.5, [{"t": " ", "s": 10}], fill=GREY)
    box(s, x + 0.3, 2.75, 1.3, 1.3, fill=WHITE, shape=MSO_SHAPE.OVAL)
    picture(s, ico, x + 0.4, 2.85, w=1.1)
    text(s, x + 0.3, 4.35, 3.0, 1.5, [{"t": r, "s": 20, "b": True, "c": INK}])
text(s, 0.92, 6.2, 10.4, 0.6, [{"t": "Jouw situatie lijkt op die van Klant K: ook jullie werken aan funnels en willen de oorzaak van uitval begrijpen.", "s": 18, "c": MUTED}])

# ------------------------------------------------ Tussenslide: hoofdstuk 2
agenda_slide(CH2, None, active=1)

# ------------------------------------------------ Hoofdstuk 2: Werken in klantreizen
s = content("Funnels meten stappen. Journeys tonen waarom.", CH2)
picture(s, VIS + "klantreis-journey-pad.png", 0.92, 2.4, w=7.9)
card(s, 9.2, 2.4, 3.2, 1.85, [{"t": "Funnel-analyse", "s": 20, "b": True, "c": INK, "sa": 6},
                              {"t": "Meet het aandeel bezoekers dat per stap doorgaat, binnen één vaste route.", "s": 14, "c": MUTED, "sa": 6},
                              {"t": "Zegt wát er misgaat.", "s": 14, "b": True, "c": INK}],
     fill=GREY, ml=0.25, mt=0.2)
card(s, 9.2, 4.45, 3.2, 1.85, [{"t": "Journey-analyse", "s": 20, "b": True, "c": LIME, "sa": 6},
                              {"t": "Volgt de werkelijke reis van de klant, over alle kanalen heen.", "s": 14, "c": WHITE, "sa": 6},
                              {"t": "Zegt waarom het misgaat.", "s": 14, "b": True, "c": WHITE}],
     fill=G800, ml=0.25, mt=0.2)

# ------------------------------------------------ Klantreis: touchpoints en overslaan
import math
from pptx.enum.dml import MSO_LINE
ICO = "/workspace/journey_mapping/.claude/skills/cx-pre-sale-presentatie/assets/icons/"
s = content("De klant wordt geforceerd touchpoints over te slaan naar een human assisted kanaal", CH2, title_size=28)
X0, SP, MID, AMP = 1.91, 1.37, 4.4, 1.2
def wx(t): return X0 + SP * t
def wy(t): return MID + AMP * math.cos(math.pi * t)
def polyline(sl, pts, color, width, dash=None):
    E = lambda v: int(Inches(v))
    b = sl.shapes.build_freeform(E(pts[0][0]), E(pts[0][1]), scale=1.0)
    b.add_line_segments([(E(x), E(y)) for x, y in pts[1:]], close=False)
    shp = b.convert_to_shape()
    shp.fill.background()
    shp.line.color.rgb = color
    shp.line.width = Pt(width)
    shp.shadow.inherit = False
    if dash:
        shp.line.dash_style = dash
    return shp
# golflijn (grijs) en het pad van de klant (oranje)
polyline(s, [(wx(t / 50), wy(t / 50)) for t in range(-25, 376)], GREYGREEN, 4)
polyline(s, [(wx(t / 50), wy(t / 50)) for t in range(0, 201)], ORANGE, 6)
polyline(s, [(wx(t / 50), wy(t / 50)) for t in range(300, 351)], ORANGE, 6)
# overslag: klant gaat van bevestigingsmail naar telefoongesprek
bridge = [(wx(4) + u / 20 * (wx(6) - wx(4)), wy(4) - 0.9 * math.sin(math.pi * u / 20)) for u in range(0, 21)]
polyline(s, bridge, ORANGE, 3, dash=MSO_LINE.DASH)
# touchpoints
nodes = [("Online advertentie", "sf-target-goal-t.png"), ("Landingspagina", "sf-worldwideweb-analytics-t.png"),
         ("Uitlegpagina", "sf-lightbulb-didyouknow-t.png"), ("Conversiepagina", "sf-puzzlepieces-document-t.png"),
         ("Bevestigingsmail", "sf-document-check-t.png"), ("Mijn omgeving", "sf-persona-t.png"),
         ("Telefoongesprek", "sf-persona-speech-t.png"), ("Nieuwsbrief", "sf-worldwideweb-analytics-t.png")]
D = 0.72
for i, (name, ico) in enumerate(nodes):
    cx, cy = wx(i), wy(i)
    skipped = (i == 5)
    box(s, cx - D / 2, cy - D / 2, D, D, fill=WHITE, shape=MSO_SHAPE.OVAL, line=GREYGREEN if skipped else G800, line_w=3.5)
    picture(s, ICO + ico, cx - 0.2, cy - 0.2, w=0.4)
    if i % 2 == 1:
        ly = cy - D / 2 - 0.5
    else:
        ly = cy + D / 2 + 0.1
    text(s, cx - 1.0, ly, 2.0, 0.4, [{"t": name, "s": 14, "c": GREYGREEN if skipped else G800, "a": PP_ALIGN.CENTER}])
card(s, 7.85, 5.22, 1.85, 0.5, [{"t": "Digital journey", "s": 11, "b": True, "c": ORANGE, "a": PP_ALIGN.CENTER},
                             {"t": "verbroken", "s": 11, "b": True, "c": ORANGE, "a": PP_ALIGN.CENTER}],
     fill=WHITE, anchor=MSO_ANCHOR.MIDDLE, radius=0.5, ml=0.02, mt=0.0, line=ORANGE, line_w=1.5)
# label op het stuk tussen bevestigingsmail (t=4) en mijn omgeving (t=5), gedraaid langs de lijn
# horizontaal label, links naast het stuk tussen bevestigingsmail (t=4) en mijn omgeving (t=5), op de hoogte van het midden
card(s, 7.635, 4.0, 1.05, 0.5, [{"t": "2FA nodig om", "s": 10, "b": True, "c": G800, "a": PP_ALIGN.CENTER},
                               {"t": "in te loggen", "s": 10, "b": True, "c": G800, "a": PP_ALIGN.CENTER}],
     fill=WHITE, anchor=MSO_ANCHOR.MIDDLE, radius=0.3, ml=0.02, mt=0.0)
text(s, 0.92, 6.55, 9.5, 0.4, [{"t": "De features op zichzelf werken goed, maar niet in elke klantreis.", "s": 14, "c": MUTED}])

s = content("Van probleem naar oplossing in zeven stappen", CH2)
acts = ["De basis leggen", "Bestaande data bekijken", "Voer onderzoek uit", "Verbind de punten",
        "Definieer kansen", "Ideeën genereren", "Ideeën uitwerken"]
step, bw = 1.6, 1.4
zone1_w = 5 * step - 0.2
box(s, 0.92, 2.42, zone1_w, 0.08, fill=G800, radius=0)
box(s, 0.92 + 5 * step, 2.42, 2 * step - 0.2, 0.08, fill=ORANGE, radius=0)
text(s, 0.92, 2.05, zone1_w, 0.3, [{"t": "Probleemruimte", "s": 14, "b": True, "c": G800}])
text(s, 0.92 + 5 * step, 2.05, 2 * step, 0.3, [{"t": "Oplossingsruimte", "s": 14, "b": True, "c": ORANGE}])
for i, a in enumerate(acts):
    x = 0.92 + i * step
    box(s, x, 2.7, bw, 1.6, fill=GREY, radius=0.08)
    box(s, x + bw / 2 - 0.25, 2.85, 0.5, 0.5, fill=G800, shape=MSO_SHAPE.OVAL)
    fill_tf(s.shapes[-1].text_frame, [{"t": str(i), "s": 15, "b": True, "c": WHITE, "a": PP_ALIGN.CENTER}],
            anchor=MSO_ANCHOR.MIDDLE, ml=0, mt=0)
    text(s, x + 0.08, 3.5, bw - 0.16, 0.7, [{"t": a, "s": 13, "b": True, "c": INK, "a": PP_ALIGN.CENTER}])
line_y = 5.3
box(s, 0.92, line_y, 11.5, 0.05, fill=GREYGREEN, radius=0)
for idx, label in [(0, "Focus bepalen"), (4, "Geprioriteerde kansen"), (6, "Geprioriteerde oplossingen")]:
    cx = 0.92 + idx * step + bw / 2
    box(s, cx - 0.14, line_y - 0.12, 0.28, 0.28, fill=ORANGE, shape=MSO_SHAPE.OVAL)
    text(s, cx - 1.15, line_y + 0.3, 2.3, 0.4, [{"t": label, "s": 15, "b": True, "c": INK, "a": PP_ALIGN.CENTER}])
text(s, 10.9, line_y - 0.55, 1.52, 0.35, [{"t": "Delivery", "s": 15, "b": True, "c": ORANGE, "a": PP_ALIGN.RIGHT}])

s = content("Acht stappen naar een nieuwe werkwijze", CH2)
k8 = [
    ("Urgentie creëren", "Van één pagina naar de hele reis"),
    ("Coalitie bouwen", "Multidisciplinair team"),
    ("Visie vormen", "IDO: optimaliseren op inzicht"),
    ("Visie communiceren", "Trainingen en workshops"),
    ("Obstakels wegnemen", "Backlog, sprints, kwartaalfocus"),
    ("Korte-termijn successen", "E-sim-reis als quick win"),
    ("Versnellen", "Journey data model en development capaciteit"),
    ("Verankeren", "IDO in de reguliere processen"),
]
kw, kh = 2.7, 1.85
kgap = (11.5 - 4 * kw) / 3
for i, (t1, t2) in enumerate(k8):
    r, c = divmod(i, 4)
    x = 0.92 + c * (kw + kgap)
    y = 2.35 + r * (kh + 0.2)
    box(s, x, y, kw, kh, fill=GREY, radius=0.08)
    box(s, x + 0.25, y + 0.22, 0.5, 0.5, fill=G800, shape=MSO_SHAPE.OVAL)
    fill_tf(s.shapes[-1].text_frame, [{"t": str(i + 1), "s": 15, "b": True, "c": WHITE, "a": PP_ALIGN.CENTER}],
            anchor=MSO_ANCHOR.MIDDLE, ml=0, mt=0)
    text(s, x + 0.25, y + 0.8, kw - 0.45, 0.55, [{"t": t1, "s": 16, "b": True, "c": INK}])
    text(s, x + 0.25, y + 1.36, kw - 0.45, 0.42, [{"t": t2, "s": 13, "c": MUTED}])

s = content("Data verzamelen: twee sporen", CH2)
w9 = 7.6
picture(s, VIS + "klantreis-data-verzamelen.png", (13.333 - w9) / 2, 2.35, w=w9)
card(s, 10.6, 3.0, 1.85, 0.85, [{"t": "Handmatige analyses", "s": 13, "b": True, "c": INK, "a": PP_ALIGN.CENTER}],
     fill=None, line=GREYGREEN, anchor=MSO_ANCHOR.MIDDLE, radius=0.12, ml=0.08, mt=0.03)
box(s, 11.4, 3.95, 0.3, 0.5, fill=ORANGE, shape=MSO_SHAPE.DOWN_ARROW)
card(s, 10.6, 4.55, 1.85, 1.15, [{"t": "Journey data model", "s": 14, "b": True, "c": WHITE, "sa": 4, "a": PP_ALIGN.CENTER},
                                 {"t": "Versnelling: stap 7 uit de werkwijze", "s": 11, "c": WHITE, "a": PP_ALIGN.CENTER}],
     fill=ORANGE, anchor=MSO_ANCHOR.MIDDLE, radius=0.12, ml=0.08, mt=0.03)

s = content("Het JDM verbindt alle touchpoints", CH2)
picture(s, VIS + "jdm-hub-variant.png", 0.92, 2.4, w=7.0)
layers = [("Identity", "Dezelfde klant herkennen"),
          ("Events", "Interacties uniform vastleggen"),
          ("Stitching", "Losse events tot één reis"),
          ("Semantic", "Eén betekenis, ook voor AI")]
for i, (n, d) in enumerate(layers):
    y = 2.4 + i * 0.8
    card(s, 8.4, y, 4.0, 0.72, [{"t": n, "s": 17, "b": True, "c": INK, "sa": 1},
                                {"t": d, "s": 13, "c": MUTED}],
         fill=GREY, anchor=MSO_ANCHOR.MIDDLE, ml=0.3, mt=0.02)
    box(s, 8.4 - 0.12, y + 0.18, 0.12, 0.36, fill=ORANGE if i < 2 else GREYGREEN, radius=0)
card(s, 8.4, 5.62, 4.0, 0.7, [{"t": "Al veel gedaan: onze technische webanalisten vangen de data voor identity en events al af.",
                               "s": 12, "b": True, "c": WHITE}],
     fill=ORANGE, anchor=MSO_ANCHOR.MIDDLE, radius=0.12, ml=0.15, mt=0.03)

# ------------------------------------------------ Voorbeeld journey data model (afbeelding in contentslide)
s = content("Events koppelen aan één journey", CH2)
picture(s, "/workspace/journey_mapping/docs/visualisatie/journey-koppeling-variant.png", 0.92, 2.4, w=10.0)

# ------------------------------------------------ Monitoren, niet documenteren
s = content("Monitoren, niet documenteren", CH2)
cols = [
    ("Documenteren", GREY, INK, MUTED, S_IC2 + "sf-puzzlepieces-document-t.png",
     ["Handmatig bijhouden kost veel administratie", "Een momentopname die snel verouderd", "Weinig meegedaan door de teams"]),
    ("Monitoren", G800, WHITE, LIGHTG, S_IC2 + "sf-worldwideweb-analytics-t.png",
     ["Gebaseerd op de werkelijke data", "Actueel: de data ververst zelf", "Geen la: altijd relevant voor het team"]),
]
for i, (head, f, hc, lc, ico, pts) in enumerate(cols):
    x = 0.92 + i * 6.0
    card(s, x, 2.4, 5.5, 3.4, [{"t": " ", "s": 10}], fill=f)
    picture(s, ico, x + 0.35, 2.7, w=0.9)
    text(s, x + 1.5, 2.9, 3.8, 0.5, [{"t": head, "s": 26, "b": True, "c": hc}])
    text(s, x + 0.35, 4.0, 4.9, 1.7, [{"t": "–  " + p_, "s": 17, "c": hc, "sa": 8} for p_ in pts])
text(s, 0.92, 6.05, 10.4, 0.5, [{"t": "We voorkomen dat dit puur documentatie wordt. We houden de data actueel, zodat wat we doen relevant blijft.", "s": 16, "c": MUTED}])

# ------------------------------------------------ Tussenslide: hoofdstuk 3
agenda_slide(CH3, None, active=2)

# ------------------------------------------------ Hoofdstuk 3: JDM & AI
s = content("Eén dataset met alle bronnen", CH3)
picture(s, VIS + "llm-vraag-variant.png", 0.92, 2.4, w=7.9)
facts = [("2", "bronnen"), ("1", "journey data model"), ("1", "antwoord over de reis")]
for i, (n, t) in enumerate(facts):
    y = 2.4 + i * 1.35
    card(s, 9.2, y, 3.2, 1.15, [{"t": n, "s": 40, "b": True, "c": G800 if i != 1 else ORANGE, "sa": 0},
                                {"t": t, "s": 15, "c": INK}],
         fill=GREY, anchor=MSO_ANCHOR.MIDDLE, ml=0.25)

s = content("Met het JDM ziet AI de hele reis", CH3)
picture(s, VIS + "chatvensters-variant.png", 0.92, 2.4, w=7.9)
text(s, 9.2, 2.35, 3.2, 0.8, [{"t": "JDM als versterker van conversational analytics", "s": 15, "b": True, "c": G800}])
card(s, 9.2, 3.25, 3.2, 1.4, [{"t": "1 bron", "s": 24, "b": True, "c": INK, "sa": 6},
                              {"t": "Web data: het antwoord, zonder de reden", "s": 14, "c": MUTED}],
     fill=GREY, ml=0.25, mt=0.2)
card(s, 9.2, 4.8, 3.2, 1.4, [{"t": "2 bronnen", "s": 24, "b": True, "c": LIME, "sa": 6},
                             {"t": "Web data en klantfeedback: het antwoord met de reden", "s": 14, "c": WHITE}],
     fill=G800, ml=0.25, mt=0.2)

s = content("Handmatig is snel. JDM schaalt.", CH3)
cols = [
    ("Handmatig", GREY, INK, MUTED,
     ["Snel te starten", "Lage investering vooraf", "Diepgaand kwalitatief inzicht", "Team leert het vak"],
     ["Eenmalige momentopname", "Veel handwerk, traag", "Lastig op te schalen", "Foutgevoelig"]),
    ("Journey data model", G800, WHITE, LIGHTG,
     ["Continu actueel", "Eén bron van waarheid", "Schaalbaar over alle journeys", "Klaar voor AI"],
     ["Hogere investering vooraf", "Vraagt afspraken over ID's en events", "Langere weg naar eerste waarde", "Vraagt data governance"]),
]
for i, (head, f, hc, lc, pros, cons) in enumerate(cols):
    x = 0.92 + i * 6.0
    paras = [{"t": head, "s": 26, "b": True, "c": hc, "sa": 14}]
    for p in pros:
        paras.append({"t": f"+  {p}", "s": 15, "b": True, "c": LIME if i == 1 else G800, "sa": 4})
    paras.append({"t": " ", "s": 10, "sa": 6})
    for c in cons:
        paras.append({"t": f"–  {c}", "s": 15, "c": lc, "sa": 4})
    card(s, x, 2.35, 5.5, 3.9, paras, fill=f, ml=0.4, mt=0.3, radius=0.05)

# ------------------------------------------------ Tussenslide: hoofdstuk 4
agenda_slide(CH4, None, active=3)

# ------------------------------------------------ Hoofdstuk 4: Plan van aanpak
s = content("Plan van aanpak in drie fasen", CH4)
phases = [
    (["Maand 1", "Wij instrueren: één journey handmatig doorlopen"],
     "Hele werkwijze doorlopen voor de journey 'ik wil lid worden met product lidmaatschap'",
     "Ontdekken: zijn alle bronnen aan elkaar te koppelen?"),
    (["Maand 2-3", "Opbouw journey data model.", "Wij begeleiden: team doet de analyses"],
     "Nieuwe journeys doorlopen en de werkwijze onder de knie krijgen",
     "Bouwen: klein beginnen en steeds een bron toevoegen aan het journey data model"),
    (["Maand 3+", "Opschalen en versnellen.", "Wij coachen: Team draait zelf"],
     "Conversational analytics, aangesloten op het journey data model",
     "Versnellen: AI gebruiken om inzichten uit het journey data model te genereren"),
]
for i, (head, lane_h, lane_j) in enumerate(phases):
    x = 0.92 + i * 3.95
    head_paras = [{"t": head[0], "s": 18, "b": True, "c": WHITE, "sa": 2}]
    head_paras += [{"t": t, "s": 12, "c": LIGHTG} for t in head[1:]]
    card(s, x, 2.35, 3.6, 0.95, head_paras, fill=G800, anchor=MSO_ANCHOR.MIDDLE, ml=0.25)
    card(s, x, 3.4, 3.6, 1.2, [{"t": "Handmatig", "s": 12, "b": True, "c": MUTED, "sa": 2},
                               {"t": lane_h, "s": 15, "b": True, "c": INK}],
         fill=GREY, anchor=MSO_ANCHOR.MIDDLE, ml=0.25)
    card(s, x, 4.75, 3.6, 1.2, [{"t": "Journey data model", "s": 12, "b": True, "c": WHITE, "sa": 2},
                                {"t": lane_j, "s": 15, "b": True, "c": WHITE}],
         fill=ORANGE, anchor=MSO_ANCHOR.MIDDLE, ml=0.25)

# ------------------------------------------------ Prijzen onder het plan (optie 1, optie 2, apart)
card(s, 0.92, 6.1, 3.3, 0.8, [{"t": "Optie 1 · Handmatige journey map", "s": 12, "b": True, "c": INK, "sa": 1},
                              {"t": "€ 23.840 excl. btw", "s": 17, "b": True, "c": G800, "sa": 1},
                              {"t": "Plan de eerste journey in", "s": 10, "c": MUTED}],
     fill=GREY, anchor=MSO_ANCHOR.MIDDLE, ml=0.15, mt=0.02, radius=0.12)
card(s, 4.45, 6.1, 3.3, 0.8, [{"t": "Optie 2a · Journey data model", "s": 12, "b": True, "c": WHITE, "sa": 1},
                              {"t": "€ 47.680 excl. btw", "s": 17, "b": True, "c": LIME, "sa": 1},
                              {"t": "Bouw het fundament", "s": 10, "c": LIGHTG}],
     fill=G800, anchor=MSO_ANCHOR.MIDDLE, ml=0.15, mt=0.02, radius=0.12)
card(s, 7.98, 6.1, 3.3, 0.8, [{"t": "Optie 2b · Conversational analytics", "s": 12, "b": True, "c": INK, "sa": 1},
                             {"t": "€ 5.960 excl. btw", "s": 17, "b": True, "c": G800, "sa": 1},
                             {"t": "Aanvullend op optie 2a", "s": 10, "c": MUTED}],
     fill=None, line=G800, anchor=MSO_ANCHOR.MIDDLE, ml=0.15, mt=0.02, radius=0.12)

# ------------------------------------------------ Slot: waarom nu starten
s = content("Waarom nu starten?", CH4)
reasons = [
    ("1", "Jullie bouwen al", "Jullie lopen al een POC met conversational analytics. Het JDM maakt die sterker."),
    ("2", "Digitaal groeit door", "Meer journeys die volledig digitaal verlopen, vragen om grip op elke reis."),
    ("3", "Klein beginnen, snel waarde", "Met één journey starten. Na de eerste maanden heeft het team de werkwijze in handen."),
    ("4", "Data is er al", "Onze technische webanalisten vangen de data al af. Het fundament ligt er."),
]
for i, (n, t, d) in enumerate(reasons):
    r, c = divmod(i, 2)
    x = 0.92 + c * 5.9
    y = 2.35 + r * 2.0
    card(s, x, y, 5.6, 1.8, [{"t": n, "s": 28, "b": True, "c": ORANGE, "sa": 4},
                             {"t": t, "s": 20, "b": True, "c": INK, "sa": 4},
                             {"t": d, "s": 15, "c": MUTED}],
         fill=GREY, ml=0.3, mt=0.22)

# ------------------------------------------------ Advies: journey data model uitbreiden
s = content("Advies: het journey data model stap voor stap uitbreiden", CH4, title_size=30)
picture(s, VIS + "jdm-hub-callcenter-variant.png", 0.92, 2.4, w=6.0)
card(s, 7.3, 2.4, 5.1, 1.05, [{"t": "Nu", "s": 13, "b": True, "c": ORANGE, "sa": 3},
                              {"t": "Klein beginnen met web, klantfeedback, AB-tests en heatmaps via Clarity", "s": 15, "b": True, "c": INK}],
     fill=GREY, ml=0.25, mt=0.12)
card(s, 7.3, 3.6, 5.1, 1.05, [{"t": "Volgende stap", "s": 13, "b": True, "c": WHITE, "sa": 3},
                              {"t": "Callcenter koppelen, met ID's die overeenkomen met het klantnummer", "s": 15, "b": True, "c": WHITE}],
     fill=ORANGE, ml=0.25, mt=0.12)
card(s, 7.3, 4.8, 5.1, 1.05, [{"t": "Daarna", "s": 13, "b": True, "c": ORANGE, "sa": 3},
                              {"t": "Chat, e-mail en brieven, winkelbezoek, back-office tickets, app gedrag en logistiek", "s": 15, "b": True, "c": INK}],
     fill=GREY, ml=0.25, mt=0.12)
card(s, 0.92, 6.0, 10.3, 0.6, [{"t": "Advies: breid stap voor stap uit, en controleer bij elke bron of de journey-inzichten kloppen.", "s": 15, "b": True, "c": WHITE, "a": PP_ALIGN.CENTER}],
     fill=G800, anchor=MSO_ANCHOR.MIDDLE)

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
