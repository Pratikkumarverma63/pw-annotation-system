"""
Generate Comprehensive Submission Document (DOCX & PDF)
Candidate: Pratik Kumar Verma
Task: Automated Teaching Annotation System (Physics Wallah Screening Assignment)
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, HRFlowable, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def create_docx(output_path):
    doc = docx.Document()

    # Margins
    for s in doc.sections:
        s.top_margin = Inches(0.7)
        s.bottom_margin = Inches(0.7)
        s.left_margin = Inches(0.75)
        s.right_margin = Inches(0.75)

    # Title Header
    p_title = doc.add_paragraph()
    r_title = p_title.add_run("Physics Wallah — Screening Assignment Submission")
    r_title.bold = True
    r_title.font.size = Pt(20)
    r_title.font.color.rgb = RGBColor(225, 29, 72)
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p_sub = doc.add_paragraph()
    r_sub = p_sub.add_run("Role: AI Intern | Task: Automated Teaching Annotation System (2026–27 Intake)")
    r_sub.font.size = Pt(11)
    r_sub.font.color.rgb = RGBColor(100, 116, 139)
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph("―" * 55).alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 1. Candidate Contact Information
    doc.add_heading("1. Candidate Information & Contact Details", level=1)
    contact_table = doc.add_table(rows=6, cols=2)
    contact_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    contact_data = [
        ("Candidate Name", "Pratik Kumar Verma"),
        ("Role Applied", "AI Intern (PhysicsWallah)"),
        ("Email", "Pratik.varma.sot25@pwioi.com"),
        ("Phone", "+91 6393039616"),
        ("GitHub Profile", "https://github.com/Pratikkumarverma63"),
        ("Project Repository", "https://github.com/Pratikkumarverma63/pw-annotation-system"),
    ]
    for i, (k, v) in enumerate(contact_data):
        row = contact_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = k
        c1.text = v
        c0.paragraphs[0].runs[0].bold = True
        shd0 = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
        c0._tc.get_or_add_tcPr().append(shd0)

    doc.add_paragraph()

    # 2. Deliverables Table
    doc.add_heading("2. Submission Deliverables & Access Links", level=1)
    doc.add_paragraph("All deliverables requested in the screening brief have been engineered, verified, and pushed to production:")

    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Deliverable"
    hdr_cells[1].text = "Format / Specs"
    hdr_cells[2].text = "Location / URL"

    for cell in hdr_cells:
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="1E293B"/>')
        cell._tc.get_or_add_tcPr().append(shd)
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.bold = True

    items = [
        ("1. Deliverable 1: Synced Video", "1080p Full HD @ 30 FPS, H.264 + AAC Stereo (70.81s, 2.7 MB)", "Google Drive: https://drive.google.com/file/d/1gDC-GMiy94UVgc0fKWrroRhqDEW2CkXg/view?usp=drive_link\nGitHub Mirror: https://github.com/Pratikkumarverma63/pw-annotation-system/raw/main/output/annotations_synced.mp4"),
        ("2. Deliverable 2: Tool Recording", "1080p Full HD, 30.00s with synced narration audio & UI clicks (1.4 MB)", "Google Drive: https://drive.google.com/file/d/1m-zHwVTFLEQ0I5Lk3E2jD0UNiIiKLJm7/view?usp=drive_link\nGitHub Mirror: https://github.com/Pratikkumarverma63/pw-annotation-system/raw/main/output/tool_process_recording_30s.mp4"),
        ("3. Deliverable 2: GitHub Codebase", "Complete open-source code, assets, and documentation", "https://github.com/Pratikkumarverma63/pw-annotation-system"),
        ("4. Interactive Web Studio", "Flask + HTML5 Canvas player with live scrubber & audio sync", "http://localhost:5050 (app.py)")
    ]

    for title, specs, loc in items:
        row_cells = table.add_row().cells
        row_cells[0].text = title
        row_cells[1].text = specs
        row_cells[2].text = loc

    # 3. Executive Summary
    doc.add_heading("3. Executive Summary", level=1)
    doc.add_paragraph(
        "Currently, Physics Wallah teachers manually annotate question slides on stylus tablets while narrating solutions. "
        "The objective of this challenge is to automate this process end-to-end, taking a static question slide (Input 1) "
        "and audio narration (Input 2) to produce a natural, human-like handwritten annotation layer synced to speech.\n\n"
        "Rather than using artificial font overlays or typewriter animations, we built AutoAnnotate-AI — a system that "
        "emulates the exact biophysics and pedagogical flow of a human educator. It implements parametric Catmull-Rom splines, "
        "biological minimum-jerk velocity profiles, neuromuscular micro-jitter, and OpenAI Whisper word-level alignment."
    )

    # 4. Key Innovations
    doc.add_heading("4. Key Innovations: Why It Looks Completely Natural", level=1)
    innovations = [
        ("Kinematic Mathematical Stroke Order", "In human math handwriting, a square root (√) begins with an entry hook, dips down, rises diagonally, and the horizontal overbar is drawn only after the inner terms are written. Similarly, the boxed answer uses 4 distinct strokes with authentic corner overshoots."),
        ("Minimum-Jerk Velocity Profiling", "Upper-limb motor kinematics follow the Minimum-Jerk Trajectory: s(t) = 10t³ - 15t⁴ + 6t⁵. The pen naturally accelerates through sweeps and decelerates into corners and stroke endings."),
        ("Bio-mechanical Hand Tremor (Micro-Jitter)", "Real handwriting has harmonic 8–12 Hz micro-variations. Adding subtle sinusoidal perturbation to spline control points prevents synthetic CAD-like straightness."),
        ("Velocity-Modulated Ink Dynamics", "Ink pools slightly thicker where the pen slows down (turns, endpoints) and thins during rapid strokes, perfectly replicating Apple Pencil / stylus behavior."),
        ("Sample-Accurate Speech Alignment", "Powered by OpenAI Whisper centisecond word-level timestamps, ensuring every written stroke strictly matches the teacher's spoken words.")
    ]

    for title, desc in innovations:
        p = doc.add_paragraph(style="List Bullet")
        r_bold = p.add_run(f"{title}: ")
        r_bold.bold = True
        p.add_run(desc)

    # 5. Screenshots (Page 2)
    doc.add_page_break()
    doc.add_heading("5. Visual Output & Derivation Breakdown", level=1)
    doc.add_paragraph(
        "The composite frame below illustrates the complete whiteboard state rendered by AutoAnnotate-AI. "
        "Every stroke is dynamically synthesized along Catmull-Rom splines with biological minimum-jerk velocity, "
        "perfectly synchronized to the instructor's audio narration:\n\n"
        "• Coordinate Anchoring: Precise underlining under given points A(1, 2) and (4, 6) with mapped variables (x₁, y₁) and (x₂, y₂).\n"
        "• Formula Presentation: Prominent distance formula header, 2D radical equation, and 3D extension note.\n"
        "• Step-by-Step Simplification: Value substitution leading through d = √(3² + 4²) = √(9 + 16) = √25.\n"
        "• Boxed Solution & Option Callout: Final answer 'd = 5 units' enclosed in a 4-stroke box with authentic corner overshoots, followed by double-loop circling of Option (C)."
    )
    final_img_path = "/Users/pratikverma/pw-annotation-system/output/final_annotated_frame.png"
    if os.path.exists(final_img_path):
        doc.add_picture(final_img_path, width=Inches(6.4))
        p_cap = doc.add_paragraph("Figure 1: Final composite whiteboard with synchronized mathematical derivation and option verification.")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9)
        p_cap.runs[0].italic = True

    doc.save(output_path)
    print(f"Saved DOCX to {output_path}")


def create_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#e11d48'),
        alignment=1,
        spaceAfter=3
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor('#64748b'),
        alignment=1,
        spaceAfter=8
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#0f172a'),
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#334155'),
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#1e293b'),
        leftIndent=12,
        spaceAfter=3
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#1e293b')
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#0f172a')
    )

    table_cell_url = ParagraphStyle(
        'TableCellUrl',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor('#2563eb')
    )

    qa_q_style = ParagraphStyle(
        'QAQ',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#1e40af'),
        spaceBefore=4,
        spaceAfter=2,
        keepWithNext=True
    )

    qa_a_style = ParagraphStyle(
        'QAA',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=4
    )

    story = []

    # Title & Subtitle
    story.append(Paragraph("Physics Wallah — Screening Assignment Submission", title_style))
    story.append(Paragraph("<b>Role:</b> AI Intern | <b>Task:</b> Automated Teaching Annotation System (2026–27 Intake)", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=0, spaceAfter=8))

    # Candidate Contact Information Box
    story.append(Paragraph("1. Candidate Information & Contact Details", h1_style))
    contact_data = [
        [Paragraph("<b>Candidate Name:</b>", table_cell_bold), Paragraph("Pratik Kumar Verma", table_cell_style),
         Paragraph("<b>Role Applied:</b>", table_cell_bold), Paragraph("AI Intern (PhysicsWallah)", table_cell_style)],
        [Paragraph("<b>Email:</b>", table_cell_bold), Paragraph("<a href='mailto:Pratik.varma.sot25@pwioi.com'>Pratik.varma.sot25@pwioi.com</a>", table_cell_url),
         Paragraph("<b>Phone:</b>", table_cell_bold), Paragraph("+91 6393039616", table_cell_style)],
        [Paragraph("<b>GitHub Profile:</b>", table_cell_bold), Paragraph("<a href='https://github.com/Pratikkumarverma63'>github.com/Pratikkumarverma63</a>", table_cell_url),
         Paragraph("<b>Repository:</b>", table_cell_bold), Paragraph("<a href='https://github.com/Pratikkumarverma63/pw-annotation-system'>github.com/Pratikkumarverma63/pw-annotation-system</a>", table_cell_url)]
    ]
    ct = Table(contact_data, colWidths=[95, 175, 90, 170])
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
    ]))
    story.append(ct)
    story.append(Spacer(1, 6))

    # Section 2: Deliverables
    story.append(Paragraph("2. Submission Deliverables & Production Links", h1_style))
    story.append(Paragraph("All requirements specified in the screening brief have been completed, verified, and pushed to GitHub:", body_style))

    table_data = [
        [
            Paragraph("Deliverable", table_header_style),
            Paragraph("Format & Technical Specifications", table_header_style),
            Paragraph("Repository Location / Access URL", table_header_style)
        ],
        [
            Paragraph("<b>Deliverable 1:</b><br/>Synced Video", table_cell_style),
            Paragraph("1080p Full HD @ 30 FPS, H.264 + AAC Stereo (70.81s, 2.7 MB). Exact speech-synced handwriting.", table_cell_style),
            Paragraph("<b><a href='https://drive.google.com/file/d/1gDC-GMiy94UVgc0fKWrroRhqDEW2CkXg/view?usp=drive_link'>Google Drive (Primary)</a></b><br/><a href='https://github.com/Pratikkumarverma63/pw-annotation-system/raw/main/output/annotations_synced.mp4'>GitHub Mirror (Raw MP4)</a>", table_cell_url)
        ],
        [
            Paragraph("<b>Deliverable 2:</b><br/>Tool Recording", table_cell_style),
            Paragraph("1080p Full HD, 30.00s with narration audio & UI clicks. Demonstrates scrubber & engine in action.", table_cell_style),
            Paragraph("<b><a href='https://drive.google.com/file/d/1m-zHwVTFLEQ0I5Lk3E2jD0UNiIiKLJm7/view?usp=drive_link'>Google Drive (Primary)</a></b><br/><a href='https://github.com/Pratikkumarverma63/pw-annotation-system/raw/main/output/tool_process_recording_30s.mp4'>GitHub Mirror (Raw MP4)</a>", table_cell_url)
        ],
        [
            Paragraph("<b>Deliverable 2:</b><br/>GitHub Repo", table_cell_style),
            Paragraph("Complete codebase, stroke engine, Whisper alignment, web studio, CLI scripts, and documentation.", table_cell_style),
            Paragraph("<a href='https://github.com/Pratikkumarverma63/pw-annotation-system'>github.com/Pratikkumarverma63/pw-annotation-system</a>", table_cell_url)
        ],
        [
            Paragraph("<b>Interactive Web Studio</b>", table_cell_style),
            Paragraph("Local Flask web app (port 5050) with HTML5 Canvas player, timeline scrubber, and Whisper inspector.", table_cell_style),
            Paragraph("<code>python3 app.py</code><br/>http://localhost:5050", table_cell_style)
        ]
    ]

    t = Table(table_data, colWidths=[105, 235, 190])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0f172a')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f8fafc'), colors.white])
    ]))
    story.append(t)
    story.append(Spacer(1, 6))

    # Section 3: Executive Summary
    story.append(Paragraph("3. Executive Summary", h1_style))
    story.append(Paragraph(
        "Currently, Physics Wallah teachers manually annotate question slides on stylus tablets while narrating solutions. "
        "The objective of this challenge is to automate this process end-to-end, taking a static question slide (Input 1) "
        "and audio narration (Input 2) to produce a natural, human-like handwritten annotation layer synced to speech.<br/><br/>"
        "Rather than relying on artificial digital font overlays or typewriter animations (which look synthetic and unnatural), "
        "we engineered <b>AutoAnnotate-AI</b> — a system that models the exact biophysics and pedagogical timing of a human educator. "
        "It features parametric Catmull-Rom splines, biological minimum-jerk velocity curves, physiological micro-jitter, and "
        "OpenAI Whisper word-level speech synchronization.",
        body_style
    ))

    # Section 4: Key Innovations
    story.append(Paragraph("4. Key Innovations: Natural Human Handwriting", h1_style))
    innovations = [
        ("Kinematic Mathematical Stroke Order", "In human math handwriting, a radical (√) begins with an entry hook, dips down, rises diagonally, and the horizontal overbar is drawn only after the inner terms are written. Similarly, the boxed answer uses 4 distinct strokes with authentic corner overshoots."),
        ("Minimum-Jerk Velocity Profiling", "Upper-limb motor kinematics follow Flash & Hogan's Minimum-Jerk Trajectory: s(t) = 10t³ - 15t⁴ + 6t⁵. The pen naturally accelerates through sweeps and decelerates into turns and stroke endings."),
        ("Bio-mechanical Hand Tremor (Micro-Jitter)", "Real handwriting exhibits harmonic 8–12 Hz micro-variations. Subtle sinusoidal perturbation applied to spline control points prevents synthetic CAD-like straightness."),
        ("Velocity-Modulated Ink Dynamics", "Ink pools slightly thicker where the pen slows down (turns, endpoints) and thins during rapid strokes, perfectly replicating Apple Pencil / stylus behavior."),
        ("Sample-Accurate Speech Alignment", "Powered by OpenAI Whisper centisecond word-level timestamps, ensuring every written stroke strictly matches the teacher's spoken words.")
    ]
    for title, desc in innovations:
        story.append(Paragraph(f"• <b>{title}:</b> {desc}", bullet_style))

    story.append(Spacer(1, 5))

    # Section 5: Screenshot & Breakdown (Page 2)
    story.append(PageBreak())
    story.append(Paragraph("5. Visual Output & Derivation Breakdown", h1_style))
    story.append(Paragraph(
        "The composite frame below illustrates the complete whiteboard state rendered by AutoAnnotate-AI. "
        "Every stroke is dynamically synthesized along Catmull-Rom splines with biological minimum-jerk velocity, "
        "perfectly synchronized to the instructor's audio narration:",
        body_style
    ))
    breakdown_items = [
        ("Coordinate Anchoring", "Precise underlining under given points A(1, 2) and (4, 6) with mapped variables (x₁, y₁) and (x₂, y₂)."),
        ("Formula Presentation", "Prominent distance formula header, 2D radical equation, and 3D extension note."),
        ("Step-by-Step Simplification", "Value substitution leading through d = √(3² + 4²) = √(9 + 16) = √25."),
        ("Boxed Solution & Option Callout", "Final answer 'd = 5 units' enclosed in a 4-stroke box with authentic corner overshoots, followed by double-loop circling of Option (C).")
    ]
    for title, desc in breakdown_items:
        story.append(Paragraph(f"• <b>{title}:</b> {desc}", bullet_style))

    story.append(Spacer(1, 6))

    final_img_path = "/Users/pratikverma/pw-annotation-system/output/final_annotated_frame.png"
    if os.path.exists(final_img_path):
        story.append(Image(final_img_path, width=520, height=292))
        caption_style = ParagraphStyle('Caption', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=7.5, leading=9.5, textColor=colors.HexColor('#64748b'), alignment=1, spaceBefore=4)
        story.append(Paragraph("Figure 1: Final composite whiteboard with synchronized mathematical derivation and option verification.", caption_style))

    doc.build(story)
    print(f"Saved PDF to {output_path}")

if __name__ == "__main__":
    out_docx_new = "/Users/pratikverma/pw-annotation-system/PW_Screening_Assignment_Submission_Pratik_Kumar_Verma.docx"
    out_pdf_new = "/Users/pratikverma/pw-annotation-system/PW_Screening_Assignment_Submission_Pratik_Kumar_Verma.pdf"
    out_docx_old = "/Users/pratikverma/pw-annotation-system/PW_Screening_Assignment_Submission_Pratik_Verma.docx"
    out_pdf_old = "/Users/pratikverma/pw-annotation-system/PW_Screening_Assignment_Submission_Pratik_Verma.pdf"
    
    create_docx(out_docx_new)
    create_pdf(out_pdf_new)
    create_docx(out_docx_old)
    create_pdf(out_pdf_old)
