#!/usr/bin/env python3
"""Build Felipe Martins' public one-page CV using ReportLab."""
from pathlib import Path
import sys
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("curriculo.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)
PAGE_W, PAGE_H = A4
NAVY, TEAL = HexColor("#12243A"), HexColor("#33B6B1")
INK, MUTED, LINE = HexColor("#1D2938"), HexColor("#5E6B7A"), HexColor("#D9E2E8")

def draw_header(canvas, doc):
    canvas.saveState()
    header_h = 48 * mm
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H-header_h, PAGE_W, header_h, stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_H-header_h-1.4*mm, PAGE_W, 1.4*mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 22)
    canvas.drawString(18*mm, PAGE_H-19*mm, "FELIPE DE SOUZA MARTINS")
    canvas.setFillColor(HexColor("#B8E5E6"))
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(18*mm, PAGE_H-26*mm, "DESENVOLVEDOR WEB | WORDPRESS, ELEMENTOR E FRONT-END")
    canvas.setFillColor(HexColor("#EAF1F6"))
    canvas.setFont("Helvetica", 8.2)
    canvas.drawString(18*mm, PAGE_H-34*mm, "Brasília - DF  |  +55 61 98264-1134  |  felipeffsm@gmail.com")
    canvas.setFillColor(HexColor("#D4E3EB"))
    canvas.setFont("Helvetica", 7.4)
    canvas.drawString(18*mm, PAGE_H-40*mm, "Portfólio: felipesouza28.github.io/Felipe-de-Souza-Martins")
    canvas.restoreState()

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="SectionCV",fontName="Helvetica-Bold",fontSize=9.2,leading=11,textColor=NAVY,spaceBefore=6,spaceAfter=3.4))
styles.add(ParagraphStyle(name="BodyCV",fontName="Helvetica",fontSize=7.6,leading=10.3,textColor=INK,spaceAfter=1.3))
styles.add(ParagraphStyle(name="BodySmallCV",fontName="Helvetica",fontSize=7.1,leading=9.2,textColor=INK,spaceAfter=1))
styles.add(ParagraphStyle(name="RoleCV",fontName="Helvetica-Bold",fontSize=8,leading=9.7,textColor=INK,spaceAfter=.4))
styles.add(ParagraphStyle(name="MetaCV",fontName="Helvetica",fontSize=7,leading=8.7,textColor=MUTED,spaceAfter=1.3))
styles.add(ParagraphStyle(name="BulletCV",fontName="Helvetica",fontSize=7.2,leading=9.3,textColor=INK,leftIndent=8,firstLineIndent=-5,spaceAfter=.3))
styles.add(ParagraphStyle(name="SkillsCV",fontName="Helvetica",fontSize=7.2,leading=10,textColor=INK))
styles.add(ParagraphStyle(name="EducationTitleCV",fontName="Helvetica-Bold",fontSize=7.4,leading=9,textColor=INK,spaceAfter=.2))
story=[Spacer(1,51*mm)]
def section(title):
    story.append(Paragraph(title.upper(),styles["SectionCV"]))
    story.append(HRFlowable(width="100%",thickness=.55,color=LINE,spaceAfter=3.5))
def job(role,company,period,bullets):
    items=[Paragraph(role,styles["RoleCV"]),Paragraph(f"{company} | {period}",styles["MetaCV"])]
    items.extend(Paragraph("• "+x,styles["BulletCV"]) for x in bullets)
    return KeepTogether(items)

section("Resumo profissional")
story.append(Paragraph("Desenvolvedor web em formação, com experiência prática na criação, nos ajustes e na manutenção de sites em WordPress com Elementor. Atua na montagem de páginas funcionais e responsivas, em ajustes de layout e conteúdo e em suporte técnico de TI. Desenvolve projetos front-end com HTML, CSS e JavaScript, buscando interfaces bem estruturadas e fáceis de usar.",styles["BodyCV"]))
section("Experiência profissional")
story.append(job("Estagiário de TI","Conectando Pessoas | Brasília, DF","ago/2025 - atual",["Ajustes e manutenção de sites em WordPress.","Criação e edição de páginas com Elementor.","Suporte técnico em demandas de TI."]))
story.append(Spacer(1,2))
story.append(job("Sublimação","JC Camiseteria | Brasília, DF","abr/2024 - fev/2025",["Produção e personalização de estampas em camisetas; apoio ao setor de bordado."]))
story.append(Spacer(1,2))
story.append(job("Ajudante","Mr. Pastello | Brasília, DF","set/2023 - out/2023",["Suporte na preparação de alimentos e atendimento ao público."]))
section("Formação acadêmica")
left=[
 Paragraph("Análise e Desenvolvimento de Sistemas",styles["EducationTitleCV"]),
 Paragraph("Uniasselvi | Graduação em andamento | desde jul/2025",styles["MetaCV"]),Spacer(1,2),
 Paragraph("Programação Front-End",styles["EducationTitleCV"]),
 Paragraph("Senac | Curso técnico | mai/2026 - set/2026",styles["MetaCV"]),
 Paragraph("HTML, CSS, JavaScript, interfaces responsivas, boas práticas e projetos para portfólio.",styles["BodySmallCV"])]
right=[
 Paragraph("Montador e Reparador",styles["EducationTitleCV"]),
 Paragraph("SENAI | Curso técnico | nov/2023 - mar/2024",styles["MetaCV"]),Spacer(1,2),
 Paragraph("Ensino Médio",styles["EducationTitleCV"]),
 Paragraph("Centro de Ensino Médio Escola Industrial de Taguatinga | 2021 - 2023",styles["MetaCV"])]
edu=Table([[left,right]],colWidths=[86*mm,86*mm],hAlign="LEFT")
edu.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(0,0),7*mm),("LEFTPADDING",(1,0),(1,0),7*mm),("RIGHTPADDING",(1,0),(1,0),0),("LINEBEFORE",(1,0),(1,0),.55,LINE)]))
story.append(edu)
section("Competências")
skills=["WordPress","Elementor","HTML","CSS","JavaScript","Design responsivo","Git e GitHub","Suporte técnico","Montagem e manutenção de computadores","Atendimento ao cliente","Trabalho em equipe","Resolução de problemas"]
rows=[]
for i in range(0,len(skills),3):
    row=[Paragraph("• "+x,styles["SkillsCV"]) for x in skills[i:i+3]]
    row += [""]*(3-len(row))
    rows.append(row)
skill_table=Table(rows,colWidths=[57.3*mm]*3,hAlign="LEFT")
skill_table.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),3*mm),("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1)]))
story.append(skill_table)
section("Links profissionais")
story.append(Paragraph('<link href="https://felipesouza28.github.io/Felipe-de-Souza-Martins/" color="#286B83">Portfólio</link> | <link href="https://www.linkedin.com/in/felipe-de-souza-martins-90ab7222a/" color="#286B83">LinkedIn</link> | <link href="https://github.com/Felipesouza28" color="#286B83">GitHub</link>',styles["BodyCV"]))
doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=0,bottomMargin=12*mm,title="Currículo - Felipe de Souza Martins",author="Felipe de Souza Martins",subject="Desenvolvedor Web | WordPress, Elementor e Front-end")
doc.build(story,onFirstPage=draw_header,onLaterPages=draw_header)
print(f"Generated: {OUT}")
