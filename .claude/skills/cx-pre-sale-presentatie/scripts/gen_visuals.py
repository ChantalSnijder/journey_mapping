import math, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE
S="/tmp/claude-0/-workspace-journey-mapping/4817b40b-3e1f-531a-9dee-251be26bc9df/scratchpad"
SRC="/workspace/journey_mapping/docs/presentatie/pre-sale-journey-mapping.pptx"
ICO="/workspace/journey_mapping/.claude/skills/cx-pre-sale-presentatie/assets/icons/"
G800=RGBColor(0x04,0x43,0x18); ORANGE=RGBColor(0xFF,0x7A,0x00); LIME=RGBColor(0xBF,0xFF,0x3F)
INK=RGBColor(0x11,0x27,0x1A); MUTED=RGBColor(0x50,0x56,0x4F); GREY=RGBColor(0xE6,0xEB,0xE4)
WHITE=RGBColor(0xFF,0xFF,0xFF); FADE_BG=RGBColor(0xF2,0xF4,0xF0); FADE_LINE=RGBColor(0xD5,0xDB,0xD2); FADE_TXT=RGBColor(0xA9,0xB1,0xA6)
RED=RGBColor(0xF3,0x54,0x54)
prs=Presentation()
prs.slide_width=Inches(13.333)
prs.slide_height=Inches(7.5)

def fill_tf(tf, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, ml=0.05, mt=0.03):
    tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=Inches(ml); tf.margin_top=tf.margin_bottom=Inches(mt)
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=p.get("a",align)
        if "sa" in p: para.space_after=Pt(p["sa"])
        r=para.add_run(); r.text=p["t"]; f=r.font
        f.size=Pt(p.get("s",18)); f.bold=p.get("b",False); f.italic=p.get("i",False); f.color.rgb=p.get("c",INK)
def box(sl,x,y,w,h,fill=GREY,shape=MSO_SHAPE.ROUNDED_RECTANGLE,radius=0.08,line=None,line_w=1.5):
    shp=sl.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    shp.shadow.inherit=False
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: shp.adjustments[0]=radius
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb=fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb=line; shp.line.width=Pt(line_w)
    return shp
def card(sl,x,y,w,h,paras,fill=GREY,anchor=MSO_ANCHOR.TOP,align=PP_ALIGN.LEFT,ml=0.25,mt=0.2,radius=0.08,line=None,line_w=1.5,shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    shp=box(sl,x,y,w,h,fill=fill,shape=shape,radius=radius,line=line,line_w=line_w)
    fill_tf(shp.text_frame,paras,align=align,anchor=anchor,ml=ml,mt=mt); return shp
def text(sl,x,y,w,h,paras,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP):
    tb=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    fill_tf(tb.text_frame,paras,align=align,anchor=anchor,ml=0,mt=0); return tb
def picture(sl,path,x,y,w=None,h=None):
    kw={}
    if w is not None: kw["width"]=Inches(w)
    if h is not None: kw["height"]=Inches(h)
    return sl.shapes.add_picture(path,Inches(x),Inches(y),**kw)
def polyline(sl,pts,color,width,dash=None):
    E=lambda v:int(Inches(v))
    b=sl.shapes.build_freeform(E(pts[0][0]),E(pts[0][1]),scale=1.0)
    b.add_line_segments([(E(x),E(y)) for x,y in pts[1:]],close=False)
    shp=b.convert_to_shape(); shp.fill.background(); shp.line.color.rgb=color; shp.line.width=Pt(width); shp.shadow.inherit=False
    if dash: shp.line.dash_style=dash
    return shp
def new_slide(layout,title=None,subtitle=None,title_size=36):
    return prs.slides.add_slide(prs.slide_layouts[6])

# ---------- 1. Journey data model hub (variant)
s=new_slide(45)
cx,cy,rx,ry=6.67,4.45,5.1,2.3
nodes=[("Logistiek",None,None,False),
       ("Klantfeedback","Mopinion",ICO+"sf-persona-speech-t.png",True),
       ("App gedrag",None,None,False),
       ("Klantfeedback","Expoints",ICO+"sf-persona-speech-t.png",True),
       ("Winkelbezoek",None,None,False),
       ("AB-test data","Convert",ICO+"sf-target-goal-t.png",True),
       ("Back-office tickets",None,None,False),
       ("E-mails en brieven",None,None,False),
       ("Chat",None,None,False),
       ("Web","GA4",ICO+"sf-worldwideweb-analytics-t.png",True),
       ("Callcenter",None,None,False),
       ("Heatmaps en recordings","Clarity",ICO+"sf-puzzlepieces-document-t.png",True)]
pos=[]
for k,(name,vendor,icon,active) in enumerate(nodes):
    ang=math.radians(-90+k*360/len(nodes))
    pos.append((cx+rx*math.cos(ang), cy+ry*math.sin(ang)))
for (nx,ny),(name,vendor,icon,active) in zip(pos,nodes):
    polyline(s,[(cx,cy),(nx,ny)],ORANGE if active else FADE_LINE,2.25 if active else 1.0)
w,h=2.2,0.66
for (nx,ny),(name,vendor,icon,active) in zip(pos,nodes):
    x0,y0=nx-w/2,ny-h/2
    if active:
        box(s,x0,y0,w,h,fill=WHITE,radius=0.2,line=G800,line_w=2.25)
        picture(s,icon,x0+0.1,y0+0.14,w=0.38)
        text(s,x0+0.56,y0+0.08,w-0.62,h-0.16,[{"t":name,"s":13,"b":True,"c":INK},{"t":vendor,"s":11,"b":True,"c":ORANGE}],anchor=MSO_ANCHOR.MIDDLE)
    else:
        box(s,x0,y0,w,h,fill=FADE_BG,radius=0.2,line=FADE_LINE,line_w=1)
        text(s,x0+0.1,y0+0.1,w-0.2,h-0.2,[{"t":name,"s":12,"c":FADE_TXT,"a":PP_ALIGN.CENTER}],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
c=box(s,cx-1.05,cy-1.05,2.1,2.1,fill=G800,shape=MSO_SHAPE.OVAL)
fill_tf(c.text_frame,[{"t":"Journey data model","s":16,"b":True,"c":WHITE,"a":PP_ALIGN.CENTER,"sa":4},{"t":"één klant","s":12,"c":LIME,"a":PP_ALIGN.CENTER}],anchor=MSO_ANCHOR.MIDDLE,ml=0.1)
text(s,0.92,6.72,8.5,0.3,[{"t":"","s":11,"i":True,"c":MUTED}])

# ---------- 2. Events koppelen aan één journey (variant)
s=new_slide(42,"Events koppelen aan één journey","Op basis van subeventtype en funnel")
headers=["Klantnummer","Starttijd","Eindtijd","Activiteit-volgorde","Eventtype","Subeventtype","Kosten","Journey"]
rows=[
 ["K-773102","14-12 09:12","14-12 09:13","1","Online bezoek","Home page bezoeken","–","Ik wil hypotheekadvies"],
 ["K-773102","14-12 09:20","14-12 09:24","2","Online bezoek","Funnel start: hypotheek advies","–","Ik wil hypotheekadvies"],
 ["K-773102","14-12 09:31","14-12 09:31","3","Foutmelding","Error melding: dit is een verplicht veld","–","Ik wil hypotheekadvies"],
 ["K-881490","14-12 13:40","14-12 13:41","1","Online bezoek","Funnel start: lid-worden","–","Ik word lid"],
 ["K-881490","14-12 13:55","14-12 13:56","2","Online bezoek","Funnel succes: lid-worden","–","Ik word lid"],
 ["K-881490","14-12 14:05","14-12 14:07","3","Klantfeedback","Feedback: hoe wijzig ik mijn betaalgegevens","–","Ik word lid"],
]
colw=[1.35,1.15,1.15,1.25,1.4,2.55,0.8,1.85]
tshape=s.shapes.add_table(len(rows)+1,len(headers),Inches(0.92),Inches(2.3),Inches(sum(colw)),Inches(0.5+0.42*len(rows)))
t=tshape.table; t.first_row=True; t.horz_banding=False
for j,wd in enumerate(colw): t.columns[j].width=Inches(wd)
def cell(c_,txt,bold=False,color=INK,fill=None,align=PP_ALIGN.LEFT,size=12):
    c_.text=""; tf=c_.text_frame; tf.word_wrap=True
    c_.margin_left=c_.margin_right=Inches(0.08); c_.margin_top=c_.margin_bottom=Inches(0.03)
    c_.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=txt; r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=color
    if fill is None: c_.fill.background()
    else: c_.fill.solid(); c_.fill.fore_color.rgb=fill
for j,hd in enumerate(headers): cell(t.cell(0,j),hd,bold=True,color=WHITE,fill=G800,size=11)
hi_rows={2,5}
for i,row in enumerate(rows):
    base=GREY if row[0]=="K-773102" else WHITE
    for j,v in enumerate(row):
        if j==7:
            cell(t.cell(i+1,j),v,bold=True,color=WHITE,fill=ORANGE if row[0]=="K-773102" else G800,align=PP_ALIGN.CENTER,size=11)
        else:
            key=(j==5 and i in hi_rows)
            cell(t.cell(i+1,j),v,bold=key,color=ORANGE if key else INK,fill=base,align=PP_ALIGN.RIGHT if j==6 else PP_ALIGN.LEFT,size=11)
for r_ in range(len(rows)+1): t.rows[r_].height=Inches(0.5 if r_==0 else 0.42)
text(s,0.92,5.75,10.5,0.6,[{"t":"Fictieve dummydata. Klant K-773102 loopt via de home page en het hypotheekadvies, en krijgt een error melding. Klant K-881490 start, slaagt en geeft feedback in de lid-worden funnel.","s":13,"i":True,"c":MUTED}])

# ---------- 3. Eén dataset met alle bronnen (variant, klantfeedback)
s=new_slide(45)
srcs=[("Web","Bezoek aan de lid-worden funnel",2.7),("Klantfeedback","Feedback op betaalgegevens",4.25)]
for name,sub,y in srcs:
    card(s,0.92,y,2.7,1.2,[{"t":name,"s":16,"b":True,"c":INK,"sa":2},{"t":sub,"s":12,"c":MUTED}],fill=WHITE,anchor=MSO_ANCHOR.MIDDLE,ml=0.2,radius=0.12,line=G800,line_w=1.5)
polyline(s,[(3.62,3.3),(4.35,4.1)],G800,2.0)
polyline(s,[(3.62,4.85),(4.35,4.45)],G800,2.0)
jb=card(s,4.35,3.2,1.85,2.0,[{"t":"Journey data model","s":15,"b":True,"c":WHITE,"a":PP_ALIGN.CENTER,"sa":4},{"t":"één klant","s":11,"c":LIME,"a":PP_ALIGN.CENTER}],fill=G800,anchor=MSO_ANCHOR.MIDDLE,ml=0.12,radius=0.15)
box(s,6.3,4.0,0.3,0.4,fill=GREYGREEN if False else RGBColor(0x82,0x8C,0x80),shape=MSO_SHAPE.RIGHT_ARROW)
card(s,6.7,2.3,5.6,3.9,[{"t":"","s":10}],fill=GREY,radius=0.05)
box(s,6.95,2.5,0.8,0.3,fill=G800,radius=0.5)
text(s,6.95,2.5,0.8,0.3,[{"t":"LLM","s":11,"b":True,"c":WHITE,"a":PP_ALIGN.CENTER}],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
card(s,8.4,3.0,3.6,0.8,[{"t":"Waardoor wordt de grootste uitval veroorzaakt in de lid-worden funnel?","s":13,"c":WHITE}],fill=G800,anchor=MSO_ANCHOR.MIDDLE,ml=0.15,radius=0.2)
card(s,6.95,3.9,5.1,1.45,[{"t":"12% van de bezoekers aan de funnel valt uit bij betaalgegevens. Uit de klantfeedback bleek dat het onduidelijk was op welke de automatische incasso wordt afgeschreven.","s":13,"c":INK}],fill=WHITE,anchor=MSO_ANCHOR.MIDDLE,ml=0.18,radius=0.12)
card(s,6.95,5.6,5.1,0.36,[{"t":"Stel een vraag","s":12,"c":MUTED}],fill=WHITE,anchor=MSO_ANCHOR.MIDDLE,ml=0.18,radius=0.5)
text(s,0.92,6.5,8,0.3,[{"t":"Fictief voorbeeld","s":11,"i":True,"c":MUTED}])

# ---------- 4. Chatvensters: web data en web data + klantfeedback (variant)
s=new_slide(45)
def panel(x,pill,pill_w,q,a,a_h):
    y,w,h=2.2,5.6,4.1
    card(s,x,y,w,h,[{"t":"","s":10}],fill=GREY,radius=0.04)
    card(s,x+0.3,y+0.3,pill_w,0.36,[{"t":pill,"s":12,"b":True,"c":WHITE,"a":PP_ALIGN.CENTER}],fill=G800,anchor=MSO_ANCHOR.MIDDLE,radius=0.5,ml=0.08,mt=0.0)
    card(s,x+w-0.3-3.7,y+1.0,3.7,0.9,[{"t":q,"s":13,"c":WHITE}],fill=G800,anchor=MSO_ANCHOR.MIDDLE,ml=0.15,radius=0.2)
    card(s,x+0.3,y+2.15,w-0.6,a_h,[{"t":a,"s":13,"c":INK}],fill=WHITE,anchor=MSO_ANCHOR.MIDDLE,ml=0.18,radius=0.12)
    card(s,x+0.3,y+h-0.55,w-0.6,0.36,[{"t":"Stel een vraag","s":12,"c":MUTED}],fill=WHITE,anchor=MSO_ANCHOR.MIDDLE,ml=0.18,radius=0.5)
Q="Waardoor wordt de grootste uitval veroorzaakt in de lid-worden funnel?"
panel(0.92,"Zonder JDM: toegang tot web data",3.9,Q,"12% van de bezoekers aan de funnel valt uit bij betaalgegevens.",1.2)
panel(6.8,"Met JDM: web data en klantfeedback",4.5,Q,"12% van de bezoekers aan de funnel valt uit bij betaalgegevens. Uit de klantfeedback bleek dat het onduidelijk was op welke de automatische incasso wordt afgeschreven.",1.2)
text(s,0.92,6.42,8,0.3,[{"t":"Fictief voorbeeld","s":11,"i":True,"c":MUTED}])

for sl in prs.slides:
    for shp in sl.shapes:
        if shp.has_text_frame:
            for para in shp.text_frame.paragraphs:
                for r in para.runs: r.font.name="Sansation"
        if shp.has_table:
            for row in shp.table.rows:
                for c in row.cells:
                    for para in c.text_frame.paragraphs:
                        for r in para.runs: r.font.name="Sansation"
out=S+"/vv/pure.pptx"
prs.save(out); print("saved", out, len(prs.slides))
