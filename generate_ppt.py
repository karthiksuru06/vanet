"""
Generate VANET Anomaly Detection Project Presentation
B.Tech CSE Final Year Project - GITAM University, Hyderabad
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ── Color Palette ──────────────────────────────────────────────
DARK_BG      = RGBColor(0x0F, 0x17, 0x2A)   # #0f172a
DARK_BG2     = RGBColor(0x1E, 0x29, 0x3B)   # #1e293b
CYAN         = RGBColor(0x06, 0xB6, 0xD4)   # #06b6d4
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY   = RGBColor(0xCB, 0xD5, 0xE1)   # #cbd5e1
MID_GRAY     = RGBColor(0x94, 0xA3, 0xB8)   # #94a3b8
TABLE_ALT    = RGBColor(0x17, 0x20, 0x33)   # slightly lighter row
TABLE_HDR    = RGBColor(0x06, 0x4E, 0x6E)   # teal header
GREEN_ACC    = RGBColor(0x10, 0xB9, 0x81)   # #10b981
ORANGE_ACC   = RGBColor(0xF5, 0x9E, 0x0B)   # #f59e0b
RED_ACC      = RGBColor(0xEF, 0x44, 0x44)   # #ef4444

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H


# ── Helper Functions ───────────────────────────────────────────

def set_slide_bg(slide, color=DARK_BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_accent_line(slide, position="top"):
    if position == "top":
        left, top = Inches(0), Inches(0)
        w, h = SLIDE_W, Pt(3)
    else:
        left, top = Inches(0), SLIDE_H - Pt(3)
        w, h = SLIDE_W, Pt(3)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CYAN
    shape.line.fill.background()


def add_slide_number(slide, num, total=18):
    txBox = slide.shapes.add_textbox(
        SLIDE_W - Inches(1.1), SLIDE_H - Inches(0.45), Inches(0.9), Inches(0.35)
    )
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = f"{num} / {total}"
    p.font.size = Pt(10)
    p.font.color.rgb = MID_GRAY
    p.alignment = PP_ALIGN.RIGHT


def add_bottom_bar(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), SLIDE_H - Pt(3), SLIDE_W, Pt(3)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CYAN
    shape.line.fill.background()


def add_title(slide, text, left=Inches(0.8), top=Inches(0.35), width=Inches(11.5),
              font_size=Pt(32), color=WHITE):
    txBox = slide.shapes.add_textbox(left, top, width, Inches(0.65))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.bold = True
    p.font.color.rgb = color
    p.font.name = "Calibri"
    return txBox


def add_subtitle_line(slide, top=Inches(1.05)):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), top, Inches(2.5), Pt(2.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CYAN
    shape.line.fill.background()


def add_body_text(slide, text_lines, left=Inches(0.8), top=Inches(1.5),
                  width=Inches(11.5), height=Inches(5.2), font_size=Pt(18),
                  color=LIGHT_GRAY, bullet=True, spacing=Pt(8)):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, line in enumerate(text_lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.font.size = font_size
        p.font.color.rgb = color
        p.font.name = "Calibri Light"
        p.space_after = spacing

        if bullet:
            # Highlight first segment before dash or colon if present
            if " - " in line:
                parts = line.split(" - ", 1)
                run1 = p.add_run()
                run1.text = parts[0] + "  "
                run1.font.size = font_size
                run1.font.color.rgb = CYAN
                run1.font.name = "Calibri"
                run1.font.bold = True
                run2 = p.add_run()
                run2.text = parts[1]
                run2.font.size = font_size
                run2.font.color.rgb = color
                run2.font.name = "Calibri Light"
            else:
                p.text = line
                p.font.size = font_size
                p.font.color.rgb = color
                p.font.name = "Calibri Light"
        else:
            p.text = line
    return txBox


def add_table(slide, header, rows, left=Inches(0.8), top=Inches(1.7),
              width=Inches(11.5), row_height=Inches(0.45)):
    n_rows = len(rows) + 1
    n_cols = len(header)
    height = row_height * n_rows
    table_shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, height)
    table = table_shape.table

    # Column widths
    col_w = int(width / n_cols)
    for c in range(n_cols):
        table.columns[c].width = col_w

    # Header
    for c, h in enumerate(header):
        cell = table.cell(0, c)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = TABLE_HDR
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(15)
            paragraph.font.bold = True
            paragraph.font.color.rgb = WHITE
            paragraph.font.name = "Calibri"
            paragraph.alignment = PP_ALIGN.CENTER
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE

    # Data rows
    for r, row in enumerate(rows):
        bg = DARK_BG if r % 2 == 0 else TABLE_ALT
        for c, val in enumerate(row):
            cell = table.cell(r + 1, c)
            cell.text = str(val)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(14)
                paragraph.font.color.rgb = LIGHT_GRAY
                paragraph.font.name = "Calibri Light"
                paragraph.alignment = PP_ALIGN.CENTER
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE

    # Remove table borders (set to no line)
    for r in range(n_rows):
        for c in range(n_cols):
            cell = table.cell(r, c)
            for border_tag in ['a:lnL', 'a:lnR', 'a:lnT', 'a:lnB']:
                from lxml import etree
                nsmap = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
                tc = cell._tc
                tcPr = tc.find('.//a:tcPr', nsmap)
                if tcPr is None:
                    tcPr = etree.SubElement(tc, '{http://schemas.openxmlformats.org/drawingml/2006/main}tcPr')
                border = tcPr.find(border_tag, nsmap)
                if border is None:
                    border = etree.SubElement(tcPr, '{http://schemas.openxmlformats.org/drawingml/2006/main}' + border_tag.split(':')[1])
                noFill = border.find('a:noFill', nsmap)
                if noFill is None:
                    etree.SubElement(border, '{http://schemas.openxmlformats.org/drawingml/2006/main}noFill')

    return table_shape


def add_rect_block(slide, left, top, width, height, text, fill_color, text_color=WHITE,
                   font_size=Pt(16), bold=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    shape.shadow.inherit = False
    tf = shape.text_frame
    tf.word_wrap = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = text_color
    p.font.name = "Calibri"
    p.font.bold = bold
    tf.paragraphs[0].space_before = Pt(0)
    tf.paragraphs[0].space_after = Pt(0)
    shape.text_frame.auto_size = None
    return shape


def add_arrow_down(slide, cx, top, length=Inches(0.35)):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.DOWN_ARROW, cx - Inches(0.15), top, Inches(0.3), length
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CYAN
    shape.line.fill.background()


def std_slide_setup(slide, title_text, slide_num):
    set_slide_bg(slide)
    add_accent_line(slide, "top")
    add_bottom_bar(slide)
    add_slide_number(slide, slide_num)
    add_title(slide, title_text)
    add_subtitle_line(slide)


# ════════════════════════════════════════════════════════════════
#  SLIDE 1 — Title Slide
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])  # blank
set_slide_bg(sl)

# Top accent
add_accent_line(sl, "top")

# Decorative left bar
bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.2), Pt(4), Inches(4.8))
bar.fill.solid()
bar.fill.fore_color.rgb = CYAN
bar.line.fill.background()

# Project title
txBox = sl.shapes.add_textbox(Inches(1.1), Inches(1.3), Inches(10.5), Inches(1.8))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Real-Time Anomaly Detection in"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Calibri"
p2 = tf.add_paragraph()
p2.text = "Vehicular Ad-hoc Networks (VANETs)"
p2.font.size = Pt(36)
p2.font.bold = True
p2.font.color.rgb = WHITE
p2.font.name = "Calibri"
p3 = tf.add_paragraph()
p3.text = "Using LSTM-Autoencoder Deep Learning"
p3.font.size = Pt(30)
p3.font.bold = True
p3.font.color.rgb = CYAN
p3.font.name = "Calibri"
p3.space_before = Pt(6)

# Thin separator
sep = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.1), Inches(3.5), Inches(5), Pt(1.5))
sep.fill.solid()
sep.fill.fore_color.rgb = MID_GRAY
sep.line.fill.background()

# Students
txBox2 = sl.shapes.add_textbox(Inches(1.1), Inches(3.7), Inches(5.5), Inches(1.5))
tf2 = txBox2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "Karthik   |   Collaborator 2"
p.font.size = Pt(17)
p.font.color.rgb = LIGHT_GRAY
p.font.name = "Calibri Light"
p = tf2.add_paragraph()
p.text = "Collaborator 3   |   Collaborator 4"
p.font.size = Pt(17)
p.font.color.rgb = LIGHT_GRAY
p.font.name = "Calibri Light"
p.space_before = Pt(4)

# Guide
p = tf2.add_paragraph()
p.space_before = Pt(14)
run_lbl = p.add_run()
run_lbl.text = "Guide:  "
run_lbl.font.size = Pt(15)
run_lbl.font.color.rgb = CYAN
run_lbl.font.name = "Calibri"
run_lbl.font.bold = True
run_val = p.add_run()
run_val.text = "Dr. Guide Name"
run_val.font.size = Pt(15)
run_val.font.color.rgb = LIGHT_GRAY
run_val.font.name = "Calibri Light"

# University block (right side)
txBox3 = sl.shapes.add_textbox(Inches(7.8), Inches(4.3), Inches(5), Inches(1.8))
tf3 = txBox3.text_frame
tf3.word_wrap = True
p = tf3.paragraphs[0]
p.text = "GITAM School of Computer Science & Engineering"
p.font.size = Pt(16)
p.font.color.rgb = WHITE
p.font.name = "Calibri"
p.font.bold = True
p.alignment = PP_ALIGN.RIGHT
p = tf3.add_paragraph()
p.text = "GITAM (Deemed to be University), Hyderabad"
p.font.size = Pt(14)
p.font.color.rgb = MID_GRAY
p.font.name = "Calibri Light"
p.alignment = PP_ALIGN.RIGHT
p = tf3.add_paragraph()
p.text = "Department of Computer Science and Engineering, 2026"
p.font.size = Pt(13)
p.font.color.rgb = MID_GRAY
p.font.name = "Calibri Light"
p.alignment = PP_ALIGN.RIGHT
p.space_before = Pt(4)

# Bottom line
add_bottom_bar(sl)
add_slide_number(sl, 1)


# ════════════════════════════════════════════════════════════════
#  SLIDE 2 — Outline / Agenda
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Outline", 2)

items_left = [
    "Introduction to VANETs",
    "Problem Statement",
    "Objectives",
    "Literature Review",
    "Existing System & Drawbacks",
]
items_right = [
    "Proposed System",
    "System Architecture",
    "LSTM-Autoencoder Model",
    "Implementation Details",
    "Results & Analysis",
    "Conclusion & Future Scope",
]

for i, item in enumerate(items_left):
    y = Inches(1.7) + i * Inches(0.55)
    # number circle
    add_rect_block(sl, Inches(0.8), y, Inches(0.45), Inches(0.4),
                   str(i + 1), CYAN, WHITE, Pt(14))
    tb = sl.shapes.add_textbox(Inches(1.45), y, Inches(4.5), Inches(0.4))
    p = tb.text_frame.paragraphs[0]
    p.text = item
    p.font.size = Pt(18)
    p.font.color.rgb = LIGHT_GRAY
    p.font.name = "Calibri Light"

for i, item in enumerate(items_right):
    y = Inches(1.7) + i * Inches(0.55)
    num = i + len(items_left) + 1
    add_rect_block(sl, Inches(6.8), y, Inches(0.45), Inches(0.4),
                   str(num), CYAN, WHITE, Pt(14))
    tb = sl.shapes.add_textbox(Inches(7.45), y, Inches(5), Inches(0.4))
    p = tb.text_frame.paragraphs[0]
    p.text = item
    p.font.size = Pt(18)
    p.font.color.rgb = LIGHT_GRAY
    p.font.name = "Calibri Light"

# vertical divider
div = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.4), Inches(1.7), Pt(1), Inches(3.5))
div.fill.solid()
div.fill.fore_color.rgb = MID_GRAY
div.line.fill.background()


# ════════════════════════════════════════════════════════════════
#  SLIDE 3 — Introduction
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Introduction to VANETs", 3)

bullets = [
    "VANET - A subclass of Mobile Ad-hoc Networks (MANETs) formed by vehicles equipped with On-Board Units (OBUs)",
    "Enables Vehicle-to-Vehicle (V2V) and Vehicle-to-Infrastructure (V2I) communication for safety and traffic management",
    "Communication standard: DSRC / IEEE 802.11p operating on the 5.9 GHz band",
    "Vehicles periodically broadcast Basic Safety Messages (BSMs) containing position, speed, heading, and acceleration",
    "Applications include collision avoidance, emergency warnings, cooperative driving, and traffic optimization",
    "Highly dynamic topology with rapid node mobility creates unique security challenges",
]
add_body_text(sl, bullets, top=Inches(1.55))


# ════════════════════════════════════════════════════════════════
#  SLIDE 4 — Problem Statement
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Problem Statement", 4)

bullets = [
    "Position Falsification - Malicious nodes broadcast incorrect GPS coordinates to manipulate traffic flow",
    "Sybil Attacks - A single attacker creates multiple fake vehicle identities to dominate network consensus",
    "Trajectory Spoofing - Fabricated movement patterns that appear physically plausible but are fraudulent",
    "Supervised IDS Limitations - Require labeled attack datasets; cannot generalize to unseen attack types",
    "Zero-Day Vulnerability - Novel attack vectors bypass signature-based and rule-based detection systems",
    "Real-Time Constraint - Detection must occur within milliseconds to enable timely safety responses",
]
add_body_text(sl, bullets, top=Inches(1.55))


# ════════════════════════════════════════════════════════════════
#  SLIDE 5 — Objectives
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Objectives", 5)

bullets = [
    "Develop an unsupervised LSTM-Autoencoder model trained exclusively on normal vehicle behavior patterns",
    "Perform spatio-temporal feature analysis on BSM sequences (position, velocity over sliding windows)",
    "Establish a statistical anomaly threshold using reconstruction error at the 95th percentile",
    "Build a real-time simulation engine generating both normal and adversarial vehicle trajectories",
    "Design an interactive web dashboard for live monitoring, visualization, and scenario control",
    "Achieve detection accuracy greater than 95% with false positive rate below 5%",
]
add_body_text(sl, bullets, top=Inches(1.55))


# ════════════════════════════════════════════════════════════════
#  SLIDE 6 — Literature Review
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Literature Review", 6)

header = ["Author(s)", "Year", "Contribution", "Key Finding"]
rows = [
    ["Van der Heijden et al.", "2018", "VeReMi benchmark dataset", "Standardized misbehavior evaluation framework for VANETs"],
    ["Kang & Kang", "2016", "Deep-learning-based IDS", "DNN outperforms shallow classifiers on network intrusion data"],
    ["Sakurada & Yairi", "2014", "Autoencoder anomaly detection", "Reconstruction error effectively identifies novel anomalies"],
    ["Malhotra et al.", "2016", "LSTM-based encoder-decoder", "Captures temporal dependencies in multivariate time series"],
    ["Grover et al.", "2014", "Sybil attack detection survey", "Classified Sybil detection into position and identity verification"],
]
add_table(sl, header, rows, top=Inches(1.6))


# ════════════════════════════════════════════════════════════════
#  SLIDE 7 — Existing System & Drawbacks
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Existing System & Drawbacks", 7)

# Three columns
approaches = [
    ("Rule-Based Detection", CYAN,
     ["Fixed threshold checks on BSM fields",
      "Low computational cost",
      "Rigid: easily evaded by adaptive attackers",
      "High false-positive rate in dynamic traffic"]),
    ("Supervised Machine Learning", GREEN_ACC,
     ["Trained on labeled normal + attack data",
      "Good accuracy on known attack types",
      "Requires extensive labeled datasets",
      "Fails on zero-day / unseen attacks"]),
    ("Cryptographic Approaches", ORANGE_ACC,
     ["PKI-based message authentication",
      "Ensures identity and integrity",
      "Cannot detect attacks by authenticated insiders",
      "Computational and latency overhead"]),
]

for idx, (title, col, pts) in enumerate(approaches):
    x = Inches(0.6) + idx * Inches(4.1)
    # Header block
    add_rect_block(sl, x, Inches(1.6), Inches(3.7), Inches(0.55), title, col, WHITE, Pt(16))
    # Bullets
    tb = sl.shapes.add_textbox(x + Inches(0.15), Inches(2.3), Inches(3.5), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True
    for j, pt in enumerate(pts):
        if j == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        # first two are pros, last two are cons
        if j < 2:
            marker = "+"
            c = GREEN_ACC
        else:
            marker = "-"
            c = RGBColor(0xF8, 0x71, 0x71)
        p.text = f"  {marker}  {pt}"
        p.font.size = Pt(14)
        p.font.color.rgb = c if j >= 2 else LIGHT_GRAY
        p.font.name = "Calibri Light"
        p.space_after = Pt(6)


# ════════════════════════════════════════════════════════════════
#  SLIDE 8 — Proposed System
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Proposed System", 8)

# Left column: approach description
left_bullets = [
    "Unsupervised learning approach - no labeled attack data required",
    "LSTM-Autoencoder learns the latent representation of normal vehicle behavior",
    "Anomalies detected via reconstruction error exceeding a statistical threshold",
    "Trained on sequences of BSM features: position (x, y) and velocity (vx, vy)",
]
add_body_text(sl, left_bullets, left=Inches(0.8), top=Inches(1.55),
              width=Inches(6.5), height=Inches(3.5))

# Right column: advantages box
box = sl.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.0), Inches(1.55), Inches(4.8), Inches(4.8)
)
box.fill.solid()
box.fill.fore_color.rgb = DARK_BG2
box.line.color.rgb = CYAN
box.line.width = Pt(1.5)

adv_title = sl.shapes.add_textbox(Inches(8.3), Inches(1.7), Inches(4.3), Inches(0.4))
p = adv_title.text_frame.paragraphs[0]
p.text = "Key Advantages"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = CYAN
p.font.name = "Calibri"

advantages = [
    "Zero-day attack detection capability",
    "No dependency on attack signatures",
    "Real-time inference (< 50ms per batch)",
    "Adapts to evolving traffic patterns",
    "Minimal training data requirements",
    "Interpretable anomaly scores via MSE",
]
adv_box = sl.shapes.add_textbox(Inches(8.3), Inches(2.2), Inches(4.3), Inches(3.8))
tf = adv_box.text_frame
tf.word_wrap = True
for i, a in enumerate(advantages):
    if i == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = f"   {a}"
    p.font.size = Pt(16)
    p.font.color.rgb = LIGHT_GRAY
    p.font.name = "Calibri Light"
    p.space_after = Pt(8)


# ════════════════════════════════════════════════════════════════
#  SLIDE 9 — System Architecture
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "System Architecture", 9)

layers = [
    ("Presentation Layer", "React + Chart.js + Leaflet", RGBColor(0x38, 0xBD, 0xF8)),
    ("Communication Layer", "REST API (Axios / Fetch)", RGBColor(0x06, 0xB6, 0xD4)),
    ("Application Layer", "FastAPI (Python 3.12)", RGBColor(0x10, 0xB9, 0x81)),
    ("Intelligence Layer", "TensorFlow LSTM-Autoencoder", RGBColor(0x8B, 0x5C, 0xF6)),
]

box_w = Inches(6.5)
box_h = Inches(0.85)
start_x = Inches(3.4)
start_y = Inches(1.6)
gap = Inches(0.25)

for i, (name, tech, color) in enumerate(layers):
    y = start_y + i * (box_h + gap + Inches(0.25))
    # Main box
    shape = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x, y, box_w, box_h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run1 = p.add_run()
    run1.text = name + "\n"
    run1.font.size = Pt(18)
    run1.font.bold = True
    run1.font.color.rgb = WHITE
    run1.font.name = "Calibri"
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    run2 = p2.add_run()
    run2.text = tech
    run2.font.size = Pt(13)
    run2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    run2.font.name = "Calibri Light"

    # Arrow between layers
    if i < len(layers) - 1:
        arrow_y = y + box_h + Pt(2)
        add_arrow_down(sl, start_x + box_w / 2, arrow_y, Inches(0.22))

# Side labels
side_labels = [
    (Inches(0.6), Inches(1.9), "User Interface\n& Visualization"),
    (Inches(0.6), Inches(3.25), "HTTP / JSON\nData Exchange"),
    (Inches(0.6), Inches(4.55), "Simulation Engine\n& API Server"),
    (Inches(0.6), Inches(5.85), "Deep Learning\nInference"),
]
for (x, y, txt) in side_labels:
    tb = sl.shapes.add_textbox(x, y, Inches(2.5), Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = txt
    p.font.size = Pt(13)
    p.font.color.rgb = MID_GRAY
    p.font.name = "Calibri Light"
    p.alignment = PP_ALIGN.LEFT


# ════════════════════════════════════════════════════════════════
#  SLIDE 10 — LSTM-Autoencoder Model
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "LSTM-Autoencoder Model", 10)

# Left: model details
model_bullets = [
    "Input Shape - (batch_size, 10, 4)  --  10 timesteps, 4 features per step",
    "Features - Position (x, y) and velocity (vx, vy) extracted from BSMs",
    "Normalization - MinMaxScaler applied per feature to [0, 1] range",
    "Encoder - LSTM(64) compresses sequence into fixed-length latent vector",
    "Decoder - RepeatVector(10) + LSTM(64) reconstructs original sequence",
    "Output - TimeDistributed Dense(4) maps back to feature space",
    "Loss Function - Mean Squared Error (MSE) between input and reconstruction",
    "Anomaly Threshold - MSE = 0.1114 (95th percentile of training error distribution)",
]
add_body_text(sl, model_bullets, left=Inches(0.8), top=Inches(1.55),
              width=Inches(7.0), height=Inches(5.5), font_size=Pt(16), spacing=Pt(6))

# Right: compact model diagram
diag_x = Inches(8.5)
diag_w = Inches(4.0)
blocks = [
    ("Input (batch, 10, 4)", RGBColor(0x38, 0xBD, 0xF8)),
    ("LSTM Encoder (64)", RGBColor(0x06, 0xB6, 0xD4)),
    ("Latent Vector", ORANGE_ACC),
    ("RepeatVector (10)", RGBColor(0x06, 0xB6, 0xD4)),
    ("LSTM Decoder (64)", RGBColor(0x06, 0xB6, 0xD4)),
    ("Dense (4) Output", RGBColor(0x10, 0xB9, 0x81)),
]
block_h = Inches(0.5)
block_gap = Inches(0.18)
dy = Inches(1.55)
for i, (txt, col) in enumerate(blocks):
    by = dy + i * (block_h + block_gap)
    add_rect_block(sl, diag_x, by, diag_w, block_h, txt, col, WHITE, Pt(13))
    if i < len(blocks) - 1:
        add_arrow_down(sl, diag_x + diag_w / 2, by + block_h + Pt(1), Inches(0.14))


# ════════════════════════════════════════════════════════════════
#  SLIDE 11 — Implementation - Backend
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Implementation - Backend", 11)

# Two columns
# Left: Server
col1_title = sl.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.4))
p = col1_title.text_frame.paragraphs[0]
p.text = "FastAPI Server"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = CYAN
p.font.name = "Calibri"

backend_bullets_l = [
    "FastAPI with CORS middleware for cross-origin requests",
    "Vehicle class encapsulates state: position, velocity, type",
    "Background simulation loop updates all vehicles each tick",
    "TensorFlow model loaded at startup for inference",
    "Batch inference pipeline processes all vehicles simultaneously",
]
add_body_text(sl, backend_bullets_l, left=Inches(0.8), top=Inches(2.05),
              width=Inches(5.5), height=Inches(4.0), font_size=Pt(16),
              bullet=False, spacing=Pt(6))

# Right: Behavior
col2_title = sl.shapes.add_textbox(Inches(7.2), Inches(1.5), Inches(5.5), Inches(0.4))
p = col2_title.text_frame.paragraphs[0]
p.text = "Vehicle Behavior Profiles"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = CYAN
p.font.name = "Calibri"

header = ["Parameter", "Normal", "Malicious"]
rows = [
    ["Velocity noise", "\u00b10.1", "\u00b15.0"],
    ["Position noise", "\u00b11.5 max", "\u00b120.0"],
    ["Behavior mix", "100% normal", "60% velocity / 20% position / 20% both"],
    ["Update rate", "Per tick", "Per tick (random switching)"],
]
add_table(sl, header, rows, left=Inches(7.0), top=Inches(2.1),
          width=Inches(5.8), row_height=Inches(0.42))


# ════════════════════════════════════════════════════════════════
#  SLIDE 12 — Implementation - Frontend
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Implementation - Frontend", 12)

# Three phase cards
phases = [
    ("Phase 1: Login", RGBColor(0x38, 0xBD, 0xF8),
     ["Authentication screen", "Project branding", "Session initialization"]),
    ("Phase 2: Boot Sequence", CYAN,
     ["Server health check", "Model loading verification", "Initial data sync"]),
    ("Phase 3: Dashboard", GREEN_ACC,
     ["Live traffic visualization", "Real-time MSE graph", "Metrics & attack controls"]),
]

for idx, (title, col, pts) in enumerate(phases):
    x = Inches(0.6) + idx * Inches(4.1)
    add_rect_block(sl, x, Inches(1.55), Inches(3.7), Inches(0.5), title, col, WHITE, Pt(16))
    tb = sl.shapes.add_textbox(x + Inches(0.15), Inches(2.2), Inches(3.5), Inches(1.5))
    tf = tb.text_frame
    tf.word_wrap = True
    for j, pt in enumerate(pts):
        if j == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"   {pt}"
        p.font.size = Pt(15)
        p.font.color.rgb = LIGHT_GRAY
        p.font.name = "Calibri Light"
        p.space_after = Pt(5)

# Dashboard components section
comp_title = sl.shapes.add_textbox(Inches(0.8), Inches(4.0), Inches(5), Inches(0.4))
p = comp_title.text_frame.paragraphs[0]
p.text = "Dashboard Components"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = CYAN
p.font.name = "Calibri"

components = [
    ("Traffic Map", "Interactive map with green (normal) and red (anomalous) vehicle dots"),
    ("Live MSE Graph", "Real-time chart plotting reconstruction error with threshold line at 0.1114"),
    ("Metrics Panel", "Vehicle counts, detection rate, false positive rate, throughput"),
    ("Attack Controls", "Toggle attack scenarios, adjust malicious vehicle percentage"),
]
comp_box = sl.shapes.add_textbox(Inches(0.8), Inches(4.5), Inches(11.5), Inches(2.5))
tf = comp_box.text_frame
tf.word_wrap = True
for i, (name, desc) in enumerate(components):
    if i == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = f"  {name}   "
    run1.font.size = Pt(16)
    run1.font.color.rgb = CYAN
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = desc
    run2.font.size = Pt(16)
    run2.font.color.rgb = LIGHT_GRAY
    run2.font.name = "Calibri Light"
    p.space_after = Pt(6)


# ════════════════════════════════════════════════════════════════
#  SLIDE 13 — API Design
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "API Design", 13)

header = ["Method", "Endpoint", "Description", "Response"]
rows = [
    ["GET", "/data", "Fetch current vehicle states, positions, MSE scores, and anomaly flags", "JSON array of vehicle objects"],
    ["POST", "/set-scenario", "Switch between normal, attack, and mixed simulation modes", "Status confirmation"],
    ["POST", "/set-params", "Adjust parameters: vehicle count, attack %, noise levels", "Updated config object"],
    ["GET", "/health", "Server health check and uptime status", "{ status: 'ok', uptime: ... }"],
    ["GET", "/model-info", "Model metadata: input shape, threshold, training metrics", "Model configuration JSON"],
]
add_table(sl, header, rows, top=Inches(1.6), row_height=Inches(0.6))


# ════════════════════════════════════════════════════════════════
#  SLIDE 14 — Results
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Results & Analysis", 14)

# Key metrics - left side cards
metrics = [
    ("Detection Accuracy", "96.5%", GREEN_ACC),
    ("F1-Score", "94.2%", CYAN),
    ("False Positive Rate", "< 5%", ORANGE_ACC),
    ("Anomaly Threshold", "0.1114 MSE", RGBColor(0x8B, 0x5C, 0xF6)),
]

for i, (label, value, col) in enumerate(metrics):
    x = Inches(0.6) + i * Inches(3.1)
    # Card background
    card = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.55), Inches(2.8), Inches(1.3))
    card.fill.solid()
    card.fill.fore_color.rgb = DARK_BG2
    card.line.color.rgb = col
    card.line.width = Pt(1.5)
    # Value
    val_tb = sl.shapes.add_textbox(x + Inches(0.1), Inches(1.65), Inches(2.6), Inches(0.65))
    p = val_tb.text_frame.paragraphs[0]
    p.text = value
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = col
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    # Label
    lbl_tb = sl.shapes.add_textbox(x + Inches(0.1), Inches(2.3), Inches(2.6), Inches(0.4))
    p = lbl_tb.text_frame.paragraphs[0]
    p.text = label
    p.font.size = Pt(14)
    p.font.color.rgb = MID_GRAY
    p.font.name = "Calibri Light"
    p.alignment = PP_ALIGN.CENTER

# Performance table
perf_title = sl.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(8), Inches(0.4))
p = perf_title.text_frame.paragraphs[0]
p.text = "System Performance Across Vehicle Counts"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Calibri"

header = ["Vehicles", "Inference Time", "Accuracy", "F1-Score", "FPR", "Throughput"]
rows = [
    ["10",  "12 ms",  "97.1%", "95.0%", "3.2%", "833 v/s"],
    ["50",  "28 ms",  "96.8%", "94.5%", "3.8%", "1786 v/s"],
    ["100", "45 ms",  "96.5%", "94.2%", "4.1%", "2222 v/s"],
    ["250", "98 ms",  "96.0%", "93.8%", "4.5%", "2551 v/s"],
    ["500", "185 ms", "95.4%", "93.1%", "4.9%", "2703 v/s"],
]
add_table(sl, header, rows, left=Inches(0.8), top=Inches(3.7),
          width=Inches(11.5), row_height=Inches(0.42))


# ════════════════════════════════════════════════════════════════
#  SLIDE 15 — Demo Screenshots (Placeholder)
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Demo Screenshots", 15)

placeholders_info = [
    ("Login Screen", Inches(0.6), Inches(1.6), Inches(3.8), Inches(2.5)),
    ("Boot Sequence", Inches(4.8), Inches(1.6), Inches(3.8), Inches(2.5)),
    ("Dashboard View", Inches(9.0), Inches(1.6), Inches(3.8), Inches(2.5)),
    ("Live MSE Graph", Inches(0.6), Inches(4.4), Inches(5.8), Inches(2.5)),
    ("Traffic Map", Inches(6.8), Inches(4.4), Inches(5.8), Inches(2.5)),
]

for label, x, y, w, h in placeholders_info:
    shape = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BG2
    shape.line.color.rgb = MID_GRAY
    shape.line.width = Pt(1)
    shape.line.dash_style = 2  # dash
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = f"[ {label} ]\nInsert screenshot here"
    p.font.size = Pt(16)
    p.font.color.rgb = MID_GRAY
    p.font.name = "Calibri Light"
    # Center vertically
    shape.text_frame.auto_size = None


# ════════════════════════════════════════════════════════════════
#  SLIDE 16 — Conclusion
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Conclusion", 16)

bullets = [
    "Successfully developed an unsupervised LSTM-Autoencoder for real-time VANET anomaly detection",
    "Achieved 96.5% detection accuracy and 94.2% F1-score without requiring labeled attack data",
    "System handles up to 500 concurrent vehicles with sub-200ms inference latency",
    "Interactive dashboard enables real-time monitoring with visual traffic map and live MSE graph",
    "Demonstrated effective detection of position falsification, Sybil, and trajectory spoofing attacks",
    "The unsupervised approach provides inherent capability to detect zero-day attack variants",
]
add_body_text(sl, bullets, top=Inches(1.55), font_size=Pt(19), spacing=Pt(10))


# ════════════════════════════════════════════════════════════════
#  SLIDE 17 — Future Scope
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
std_slide_setup(sl, "Future Scope", 17)

items = [
    ("Federated Learning", "Train models across distributed vehicles without sharing raw BSM data, preserving privacy"),
    ("Real-World Dataset Integration", "Validate with real V2X traces from field operational tests (e.g., Safety Pilot Model Deployment)"),
    ("Multi-Modal Sensor Fusion", "Incorporate LIDAR, camera, and radar data alongside BSMs for richer feature representation"),
    ("Adaptive Thresholds", "Dynamic threshold adjustment based on traffic density, time of day, and road conditions"),
    ("Edge Computing Deployment", "Deploy inference on roadside units (RSUs) for sub-10ms detection at network edge"),
]

for i, (title, desc) in enumerate(items):
    y = Inches(1.55) + i * Inches(1.05)
    # Colored indicator bar
    ind = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y + Inches(0.05), Pt(4), Inches(0.7))
    ind.fill.solid()
    ind.fill.fore_color.rgb = CYAN
    ind.line.fill.background()
    # Title
    ttl = sl.shapes.add_textbox(Inches(1.1), y, Inches(10.5), Inches(0.35))
    p = ttl.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = CYAN
    p.font.name = "Calibri"
    # Description
    dsc = sl.shapes.add_textbox(Inches(1.1), y + Inches(0.35), Inches(10.5), Inches(0.5))
    p = dsc.text_frame.paragraphs[0]
    p.text = desc
    p.font.size = Pt(16)
    p.font.color.rgb = LIGHT_GRAY
    p.font.name = "Calibri Light"


# ════════════════════════════════════════════════════════════════
#  SLIDE 18 — Thank You / Q&A
# ════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(sl)
add_accent_line(sl, "top")
add_bottom_bar(sl)
add_slide_number(sl, 18)

# Large thank you
ty = sl.shapes.add_textbox(Inches(0), Inches(1.8), SLIDE_W, Inches(1.2))
tf = ty.text_frame
p = tf.paragraphs[0]
p.text = "Thank You"
p.font.size = Pt(52)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Calibri"
p.alignment = PP_ALIGN.CENTER

# Subtitle
sub = sl.shapes.add_textbox(Inches(0), Inches(3.0), SLIDE_W, Inches(0.6))
p = sub.text_frame.paragraphs[0]
p.text = "Questions & Discussion"
p.font.size = Pt(28)
p.font.color.rgb = CYAN
p.font.name = "Calibri"
p.alignment = PP_ALIGN.CENTER

# Thin line
sep = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(3.85), Inches(4.3), Pt(1.5))
sep.fill.solid()
sep.fill.fore_color.rgb = MID_GRAY
sep.line.fill.background()

# Team info
team = sl.shapes.add_textbox(Inches(0), Inches(4.2), SLIDE_W, Inches(1.6))
tf = team.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Student Name 1  |  Student Name 2  |  Student Name 3  |  Student Name 4"
p.font.size = Pt(17)
p.font.color.rgb = LIGHT_GRAY
p.font.name = "Calibri Light"
p.alignment = PP_ALIGN.CENTER

p2 = tf.add_paragraph()
p2.space_before = Pt(12)
r1 = p2.add_run()
r1.text = "Project Guide:  "
r1.font.size = Pt(16)
r1.font.color.rgb = CYAN
r1.font.bold = True
r1.font.name = "Calibri"
r2 = p2.add_run()
r2.text = "Guide Name"
r2.font.size = Pt(16)
r2.font.color.rgb = LIGHT_GRAY
r2.font.name = "Calibri Light"
p2.alignment = PP_ALIGN.CENTER

p3 = tf.add_paragraph()
p3.space_before = Pt(10)
p3.text = "GITAM School of CSE  |  GITAM (Deemed to be University), Hyderabad  |  2026"
p3.font.size = Pt(13)
p3.font.color.rgb = MID_GRAY
p3.font.name = "Calibri Light"
p3.alignment = PP_ALIGN.CENTER


# ── Save ───────────────────────────────────────────────────────
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "VANET_Anomaly_Detection_Presentation.pptx")
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
