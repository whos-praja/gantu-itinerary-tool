from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
import re

# ─────────────────────────────────────────────
# COLOR PALETTE
# ─────────────────────────────────────────────
GOLD        = colors.HexColor("#D4AF37")
NAVY        = colors.HexColor("#0A1628")
DARK_NAVY   = colors.HexColor("#060E1A")
LIGHT_NAVY  = colors.HexColor("#1A2744")
WHITE       = colors.white
LIGHT_GRAY  = colors.HexColor("#F8F9FA")
MID_GRAY    = colors.HexColor("#6B7280")
SLATE       = colors.HexColor("#94A3B8")
DARK_TEXT   = colors.HexColor("#1E293B")
ACCENT      = colors.HexColor("#E8C547")
MORNING_BG  = colors.HexColor("#FFFBEB")
AFTERNOON_BG= colors.HexColor("#F0F9FF")
EVENING_BG  = colors.HexColor("#F5F0FF")
MEALS_BG    = colors.HexColor("#F0FFF4")
STAY_BG     = colors.HexColor("#FFF0F0")
BORDER_LINE = colors.HexColor("#E2E8F0")

# ─────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────
def get_styles():
    return {
        "cover_brand": ParagraphStyle("cover_brand",
            fontSize=11, textColor=GOLD, alignment=TA_CENTER,
            fontName="Helvetica-Bold", spaceAfter=6, leading=16),
        "cover_destination": ParagraphStyle("cover_destination",
            fontSize=40, textColor=GOLD, alignment=TA_CENTER,
            fontName="Helvetica-Bold", spaceAfter=4, leading=46),
        "cover_subtitle": ParagraphStyle("cover_subtitle",
            fontSize=14, textColor=WHITE, alignment=TA_CENTER,
            fontName="Helvetica", spaceAfter=4, leading=20),
        "cover_detail": ParagraphStyle("cover_detail",
            fontSize=11, textColor=SLATE, alignment=TA_CENTER,
            fontName="Helvetica", spaceAfter=3, leading=16),
        "cover_occasion": ParagraphStyle("cover_occasion",
            fontSize=13, textColor=ACCENT, alignment=TA_CENTER,
            fontName="Helvetica-Bold", leading=20),
        "cover_footer": ParagraphStyle("cover_footer",
            fontSize=9, textColor=GOLD, alignment=TA_CENTER,
            fontName="Helvetica-Bold", leading=14),
        "page_title": ParagraphStyle("page_title",
            fontSize=16, textColor=NAVY, fontName="Helvetica-Bold",
            spaceBefore=0, spaceAfter=4, leading=22),
        "overview_text": ParagraphStyle("overview_text",
            fontSize=11, textColor=DARK_TEXT, fontName="Helvetica",
            spaceBefore=4, spaceAfter=8, leading=18, alignment=TA_JUSTIFY),
        "section_label": ParagraphStyle("section_label",
            fontSize=9, textColor=GOLD, fontName="Helvetica-Bold",
            leading=13, alignment=TA_CENTER),
        "section_content": ParagraphStyle("section_content",
            fontSize=10, textColor=DARK_TEXT, fontName="Helvetica",
            leading=16, spaceBefore=0, spaceAfter=0),
        "note_text": ParagraphStyle("note_text",
            fontSize=10, textColor=DARK_TEXT, fontName="Helvetica",
            spaceBefore=3, spaceAfter=4, leading=16),
        "footer_text": ParagraphStyle("footer_text",
            fontSize=8, textColor=MID_GRAY, alignment=TA_CENTER,
            fontName="Helvetica", leading=12),
        "table_header": ParagraphStyle("table_header",
            fontSize=9, textColor=WHITE, fontName="Helvetica-Bold",
            alignment=TA_CENTER, leading=13),
        "table_cell": ParagraphStyle("table_cell",
            fontSize=9, textColor=DARK_TEXT, fontName="Helvetica",
            leading=14, alignment=TA_LEFT),
        "table_cell_center": ParagraphStyle("table_cell_center",
            fontSize=9, textColor=DARK_TEXT, fontName="Helvetica",
            leading=14, alignment=TA_CENTER),
    }

# ─────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────
def build_cover(story, data, styles):
    story.append(Spacer(1, 45*mm))

    story.append(Paragraph("✈  G A N T U", styles['cover_brand']))
    story.append(Paragraph("TRAVEL & EXPERIENCES", ParagraphStyle(
        "sub_brand", fontSize=8, textColor=SLATE, alignment=TA_CENTER,
        fontName="Helvetica", spaceAfter=10, leading=12, letterSpacing=3
    )))

    story.append(HRFlowable(width="55%", thickness=1, color=GOLD,
                            hAlign='CENTER', spaceAfter=14))

    story.append(Paragraph(data['destination'].upper(), styles['cover_destination']))
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph(
        f"A Curated Journey for <b>{data['customer_name']}</b>",
        styles['cover_subtitle']
    ))

    story.append(Spacer(1, 8*mm))
    story.append(HRFlowable(width="35%", thickness=0.5,
                            color=colors.HexColor("#4A5568"),
                            hAlign='CENTER', spaceAfter=10))

    # Trip Details Row
    details = [
        ["📅  Dates", f"{data['start_date']}  ·  {data['num_days']} Days"],
        ["👥  Travelers", f"{data['adults']} Adults" + (f"  +  {data['children']} Children" if data.get('children') and data['children'] != '0' else "")],
        ["🏨  Stay", f"{data['accommodation']}  ·  {data['budget']}"],
    ]
    if data.get('special_occasion'):
        story.append(Spacer(1, 4*mm))
        story.append(Paragraph(f"🎉  {data['special_occasion']}", styles['cover_occasion']))
        story.append(Spacer(1, 4*mm))

    for label, value in details:
        story.append(Paragraph(
            f"<font color='#94A3B8'>{label}</font>   <font color='white'><b>{value}</b></font>",
            ParagraphStyle("det", fontSize=11, alignment=TA_CENTER,
                           fontName="Helvetica", spaceAfter=4, leading=16)
        ))

    story.append(Spacer(1, 12*mm))
    story.append(HRFlowable(width="55%", thickness=1, color=GOLD,
                            hAlign='CENTER', spaceAfter=10))
    story.append(Paragraph("Crafted exclusively by the Gantu Travel Team",
                           styles['footer_text']))
    story.append(Paragraph("www.gantu.com", styles['cover_footer']))

    story.append(PageBreak())

# ─────────────────────────────────────────────
# PARSE ITINERARY
# ─────────────────────────────────────────────
def parse_itinerary(text):
    sections = {"overview": "", "days": [], "accommodation": "", "notes": ""}
    lines = text.strip().split('\n')
    current_section = None
    current_day = None
    buffer = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if re.match(r'^TRIP\s+OVERVIEW', line, re.IGNORECASE):
            if current_day:
                sections["days"].append(current_day)
                current_day = None
            current_section = "overview"
            buffer = []

        elif re.match(r'^DAY\s+\d+', line, re.IGNORECASE):
            if current_day:
                sections["days"].append(current_day)
            if current_section == "overview" and buffer:
                sections["overview"] = " ".join(buffer)
            current_day = {"title": line, "content": []}
            current_section = "day"
            buffer = []

        elif re.match(r'^ACCOMMODATION\s+SUMMARY', line, re.IGNORECASE):
            if current_day:
                sections["days"].append(current_day)
                current_day = None
            if current_section == "overview" and buffer:
                sections["overview"] = " ".join(buffer)
            current_section = "accommodation"
            buffer = []

        elif re.match(r'^IMPORTANT\s+NOTES', line, re.IGNORECASE):
            if current_section == "accommodation" and buffer:
                sections["accommodation"] = "\n".join(buffer)
            current_section = "notes"
            buffer = []

        else:
            if current_section == "day" and current_day is not None:
                current_day["content"].append(line)
            elif current_section in ("overview", "accommodation", "notes"):
                buffer.append(line)

    if current_day:
        sections["days"].append(current_day)
    if current_section == "accommodation" and buffer:
        sections["accommodation"] = "\n".join(buffer)
    if current_section == "notes" and buffer:
        sections["notes"] = "\n".join(buffer)

    return sections

# ─────────────────────────────────────────────
# TRIP OVERVIEW PAGE
# ─────────────────────────────────────────────
def build_overview(story, data, sections, styles):
    story.append(Paragraph("TRIP OVERVIEW", styles['page_title']))
    story.append(HRFlowable(width="100%", thickness=1.5, color=GOLD, spaceAfter=12))

    if sections['overview']:
        story.append(Paragraph(sections['overview'], styles['overview_text']))

    story.append(Spacer(1, 4*mm))

    # Summary Table
    trip_data = [
        [
            Paragraph("DESTINATION", styles['table_header']),
            Paragraph("ORIGIN", styles['table_header']),
            Paragraph("DURATION", styles['table_header']),
            Paragraph("TRAVELERS", styles['table_header']),
        ],
        [
            Paragraph(data['destination'], styles['table_cell_center']),
            Paragraph(data.get('origin', 'N/A'), styles['table_cell_center']),
            Paragraph(f"{data['num_days']} Days", styles['table_cell_center']),
            Paragraph(f"{data['adults']} Adults" + (f"\n{data['children']} Children" if data.get('children') and data['children'] != '0' else ""), styles['table_cell_center']),
        ],
        [
            Paragraph("BUDGET", styles['table_header']),
            Paragraph("ACCOMMODATION", styles['table_header']),
            Paragraph("DIETARY", styles['table_header']),
            Paragraph("PACE", styles['table_header']),
        ],
        [
            Paragraph(data.get('budget', 'N/A'), styles['table_cell_center']),
            Paragraph(data.get('accommodation', 'N/A'), styles['table_cell_center']),
            Paragraph(data.get('dietary', 'N/A'), styles['table_cell_center']),
            Paragraph(data.get('pace', 'N/A'), styles['table_cell_center']),
        ],
    ]

    col_w = 42*mm
    t = Table(trip_data, colWidths=[col_w, col_w, col_w, col_w])
    t.setStyle(TableStyle([
        ('BACKGROUND',   (0, 0), (-1, 0), NAVY),
        ('BACKGROUND',   (0, 2), (-1, 2), NAVY),
        ('BACKGROUND',   (0, 1), (-1, 1), LIGHT_GRAY),
        ('BACKGROUND',   (0, 3), (-1, 3), LIGHT_GRAY),
        ('FONTNAME',     (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE',     (0, 0), (-1, -1), 9),
        ('ALIGN',        (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN',       (0, 0), (-1, -1), 'MIDDLE'),
        ('PADDING',      (0, 0), (-1, -1), 9),
        ('GRID',         (0, 0), (-1, -1), 0.5, BORDER_LINE),
        ('ROWBACKGROUNDS', (0, 1), (-1, 1), [LIGHT_GRAY]),
        ('ROWBACKGROUNDS', (0, 3), (-1, 3), [LIGHT_GRAY]),
    ]))
    story.append(t)

    # Trip Vibe Tag
    if data.get('trip_type'):
        story.append(Spacer(1, 6*mm))
        story.append(Paragraph(
            f"✦  {data['trip_type']}  ✦",
            ParagraphStyle("vibe", fontSize=10, textColor=GOLD,
                           alignment=TA_CENTER, fontName="Helvetica-Bold",
                           leading=16, spaceAfter=4)
        ))

    story.append(PageBreak())

# ─────────────────────────────────────────────
# DAY CARD BUILDER
# ─────────────────────────────────────────────
def build_day_card(day, styles):
    elements = []

    # Parse title
    title_raw = day['title'].strip()
    parts = title_raw.split('|')
    left_part = parts[0].strip() if parts else title_raw
    day_date = parts[1].strip() if len(parts) > 1 else ''

    day_match = re.match(r'DAY\s+(\d+)[:\s]*(.*)', left_part, re.IGNORECASE)
    if day_match:
        day_num_text = f"DAY {day_match.group(1)}"
        day_theme = day_match.group(2).strip().lstrip(':-').strip()
    else:
        day_num_text = "DAY"
        day_theme = left_part

    # ── Header ──
    header_data = [[
        Paragraph(f"<b>{day_num_text}</b>",
                  ParagraphStyle("dn", fontSize=10, textColor=GOLD,
                                 fontName="Helvetica-Bold", leading=14)),
        Paragraph(f"<b>{day_theme}</b>",
                  ParagraphStyle("dt", fontSize=14, textColor=WHITE,
                                 fontName="Helvetica-Bold", leading=18)),
        Paragraph(day_date,
                  ParagraphStyle("dd", fontSize=9, textColor=SLATE,
                                 fontName="Helvetica", leading=13,
                                 alignment=TA_RIGHT)),
    ]]
    header_table = Table(header_data, colWidths=[22*mm, 110*mm, 38*mm])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), NAVY),
        ('PADDING',    (0, 0), (-1, -1), 10),
        ('VALIGN',     (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN',      (2, 0), (2, 0), 'RIGHT'),
    ]))
    elements.append(header_table)

    # Section config
    section_map = {
        'morning':   ('☀️ MORNING',   MORNING_BG),
        'afternoon': ('🌤 AFTERNOON', AFTERNOON_BG),
        'evening':   ('🌙 EVENING',   EVENING_BG),
        'meals':     ('🍽 MEALS',     MEALS_BG),
        'stay':      ('🏨 STAY',      STAY_BG),
        'breakfast': ('🥐 BREAKFAST', MORNING_BG),
        'lunch':     ('🥗 LUNCH',     AFTERNOON_BG),
        'dinner':    ('🍷 DINNER',    EVENING_BG),
        'night':     ('🌙 NIGHT',     EVENING_BG),
        'notes':     ('📝 NOTES',     LIGHT_GRAY),
        'tip':       ('💡 TIP',       LIGHT_GRAY),
    }

    for line in day['content']:
        line = line.strip()
        if not line:
            continue

        matched = False
        for kw, (label, bg) in section_map.items():
            if line.lower().startswith(kw + ':') or line.lower().startswith('**' + kw):
                raw = line.split(':', 1)
                content_text = raw[1].strip() if len(raw) > 1 else ''
                content_text = content_text.replace('**', '')

                row = [[
                    Paragraph(f"<b>{label}</b>",
                              ParagraphStyle("sl", fontSize=8, textColor=NAVY,
                                             fontName="Helvetica-Bold",
                                             leading=12, alignment=TA_CENTER)),
                    Paragraph(content_text,
                              ParagraphStyle("sc", fontSize=10, textColor=DARK_TEXT,
                                             fontName="Helvetica", leading=16))
                ]]
                row_table = Table(row, colWidths=[28*mm, 142*mm])
                row_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, 0), bg),
                    ('BACKGROUND', (1, 0), (1, 0), WHITE),
                    ('PADDING',    (0, 0), (-1, -1), 9),
                    ('VALIGN',     (0, 0), (-1, -1), 'TOP'),
                    ('LINEBELOW',  (0, 0), (-1, 0), 0.5, BORDER_LINE),
                    ('LINEBEFORE', (1, 0), (1, 0), 1.5, GOLD),
                ]))
                elements.append(row_table)
                matched = True
                break

        if not matched:
            if line.startswith('-') or line.startswith('•'):
                clean = line.lstrip('-•').strip()
                elements.append(Paragraph(
                    f"• {clean}",
                    ParagraphStyle("bl", fontSize=10, textColor=DARK_TEXT,
                                   fontName="Helvetica", leading=16,
                                   leftIndent=12, spaceBefore=2, spaceAfter=2)
                ))
            elif line:
                elements.append(Paragraph(
                    line,
                    ParagraphStyle("bt", fontSize=10, textColor=DARK_TEXT,
                                   fontName="Helvetica", leading=16,
                                   spaceBefore=2, spaceAfter=2)
                ))

    elements.append(Spacer(1, 6*mm))
    return elements

# ─────────────────────────────────────────────
# BUILD ALL DAYS
# ─────────────────────────────────────────────
def build_days(story, sections, styles):
    for i, day in enumerate(sections['days']):
        day_elements = build_day_card(day, styles)
        story.append(KeepTogether(day_elements[:4]))
        for el in day_elements[4:]:
            story.append(el)
        if i < len(sections['days']) - 1:
            story.append(PageBreak())
    story.append(PageBreak())

# ─────────────────────────────────────────────
# ACCOMMODATION + NOTES
# ─────────────────────────────────────────────
def build_closing(story, sections, styles):

    # ── Accommodation ──
    story.append(Paragraph("ACCOMMODATION SUMMARY", styles['page_title']))
    story.append(HRFlowable(width="100%", thickness=1.5, color=GOLD, spaceAfter=12))

    if sections['accommodation']:
        acc_lines = [l.strip() for l in sections['accommodation'].split('\n') if l.strip()]
        acc_table_data = [[
            Paragraph("NIGHT", styles['table_header']),
            Paragraph("HOTEL", styles['table_header']),
            Paragraph("LOCATION / TYPE", styles['table_header']),
            Paragraph("HIGHLIGHT", styles['table_header']),
        ]]

        for line in acc_lines:
            line = line.lstrip('-•').strip()
            parts = [p.strip() for p in line.split('|')]
            night = parts[0] if len(parts) > 0 else ''
            hotel = parts[1] if len(parts) > 1 else ''
            loc   = parts[2] if len(parts) > 2 else ''
            highlight = parts[3] if len(parts) > 3 else ''

            acc_table_data.append([
                Paragraph(night, styles['table_cell_center']),
                Paragraph(f"<b>{hotel}</b>", styles['table_cell']),
                Paragraph(loc, styles['table_cell']),
                Paragraph(highlight, styles['table_cell']),
            ])

        if len(acc_table_data) > 1:
            acc_t = Table(acc_table_data, colWidths=[22*mm, 60*mm, 50*mm, 38*mm])
            acc_t.setStyle(TableStyle([
                ('BACKGROUND',     (0, 0), (-1, 0), NAVY),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
                ('GRID',           (0, 0), (-1, -1), 0.5, BORDER_LINE),
                ('PADDING',        (0, 0), (-1, -1), 9),
                ('VALIGN',         (0, 0), (-1, -1), 'MIDDLE'),
                ('FONTSIZE',       (0, 0), (-1, -1), 9),
            ]))
            story.append(acc_t)
        else:
            for line in acc_lines:
                story.append(Paragraph(
                    f"• {line.lstrip('-•').strip()}",
                    styles['note_text']
                ))

    story.append(Spacer(1, 10*mm))

    # ── Important Notes ──
    story.append(Paragraph("IMPORTANT NOTES", styles['page_title']))
    story.append(HRFlowable(width="100%", thickness=1.5, color=GOLD, spaceAfter=12))

    if sections['notes']:
        for line in sections['notes'].split('\n'):
            line = line.strip()
            if not line:
                continue
            if ':' in line and not line.startswith('•') and not line.startswith('-'):
                parts = line.split(':', 1)
                label = parts[0].strip().lstrip('-•').strip()
                content = parts[1].strip() if len(parts) > 1 else ''
                row = [[
                    Paragraph(f"<b>{label}</b>",
                              ParagraphStyle("nl", fontSize=9, textColor=WHITE,
                                             fontName="Helvetica-Bold",
                                             leading=13, alignment=TA_CENTER)),
                    Paragraph(content,
                              ParagraphStyle("nc", fontSize=10, textColor=DARK_TEXT,
                                             fontName="Helvetica", leading=16))
                ]]
                note_table = Table(row, colWidths=[35*mm, 135*mm])
                note_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, 0), NAVY),
                    ('BACKGROUND', (1, 0), (1, 0), LIGHT_GRAY),
                    ('PADDING',    (0, 0), (-1, -1), 8),
                    ('VALIGN',     (0, 0), (-1, -1), 'TOP'),
                    ('LINEBELOW',  (0, 0), (-1, 0), 0.5, BORDER_LINE),
                    ('LINEBEFORE', (1, 0), (1, 0), 2, GOLD),
                ]))
                story.append(note_table)
            else:
                clean = line.lstrip('-•').strip()
                if clean:
                    story.append(Paragraph(f"• {clean}", styles['note_text']))

    story.append(Spacer(1, 12*mm))

    # ── Footer ──
    story.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=8))
    story.append(Paragraph(
        "This itinerary was crafted exclusively for you by the Gantu Travel Team.",
        styles['footer_text']
    ))
    story.append(Paragraph(
        "✈  hello@gantu.com   ·   www.gantu.com   ·   @gantu.travel",
        ParagraphStyle("fc", fontSize=9, textColor=GOLD,
                       alignment=TA_CENTER, fontName="Helvetica-Bold", leading=14)
    ))

# ─────────────────────────────────────────────
# BACKGROUND CANVAS
# ─────────────────────────────────────────────
def page_background(canvas, doc):
    canvas.saveState()
    W, H = A4

    if doc.page == 1:
        # Dark cover
        canvas.setFillColor(DARK_NAVY)
        canvas.rect(0, 0, W, H, fill=True, stroke=False)
        # Gold top bar
        canvas.setFillColor(GOLD)
        canvas.rect(0, H - 6, W, 6, fill=True, stroke=False)
        # Gold bottom bar
        canvas.rect(0, 0, W, 6, fill=True, stroke=False)
        # Side accents
        canvas.setFillColor(LIGHT_NAVY)
        canvas.rect(0, 6, 5, H - 12, fill=True, stroke=False)
        canvas.rect(W - 5, 6, 5, H - 12, fill=True, stroke=False)
    else:
        # White content pages
        canvas.setFillColor(WHITE)
        canvas.rect(0, 0, W, H, fill=True, stroke=False)
        # Gold top bar
        canvas.setFillColor(GOLD)
        canvas.rect(0, H - 4, W, 4, fill=True, stroke=False)
        # Navy bottom bar
        canvas.setFillColor(NAVY)
        canvas.rect(0, 0, W, 20, fill=True, stroke=False)
        # Footer text
        canvas.setFillColor(GOLD)
        canvas.setFont("Helvetica-Bold", 7)
        canvas.drawString(20, 7, "GANTU TRAVEL & EXPERIENCES")
        canvas.setFillColor(SLATE)
        canvas.setFont("Helvetica", 7)
        canvas.drawCentredString(W / 2, 7, f"www.gantu.com")
        canvas.setFillColor(GOLD)
        canvas.setFont("Helvetica", 7)
        canvas.drawRightString(W - 20, 7, f"Page {doc.page - 1}")

    canvas.restoreState()

# ─────────────────────────────────────────────
# MAIN FUNCTION
# ─────────────────────────────────────────────
def generate_pdf(data, itinerary_text):
    output_path = f"/tmp/Gantu_Itinerary_{data['customer_name'].replace(' ', '_')}.pdf"

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=18*mm,
        leftMargin=18*mm,
        topMargin=16*mm,
        bottomMargin=22*mm,
    )

    styles = get_styles()
    story = []
    sections = parse_itinerary(itinerary_text)

    build_cover(story, data, styles)
    build_overview(story, data, sections, styles)
    build_days(story, sections, styles)
    build_closing(story, sections, styles)

    doc.build(story, onFirstPage=page_background, onLaterPages=page_background)
    return output_path