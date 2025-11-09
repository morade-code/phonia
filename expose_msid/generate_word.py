# -*- coding: utf-8 -*-
"""
Générateur de document Word pour l'exposé sur le Msid et l'école moderne
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image, ImageDraw, ImageFont
import os
from content import CONTENT

def add_page_break(doc):
    """Ajoute un saut de page"""
    doc.add_page_break()

def set_cell_border(cell, **kwargs):
    """Définit les bordures d'une cellule de tableau"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        if edge in kwargs:
            edge_data = kwargs.get(edge)
            edge_el = OxmlElement(f'w:{edge}')
            edge_el.set(qn('w:val'), 'single')
            edge_el.set(qn('w:sz'), '12')
            edge_el.set(qn('w:space'), '0')
            edge_el.set(qn('w:color'), '000000')
            tcBorders.append(edge_el)
    
    tcPr.append(tcBorders)

def create_simple_image(filename, text, bg_color, text_color):
    """Crée une image simple avec du texte pour illustration"""
    img = Image.new('RGB', (800, 400), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Utiliser une police par défaut
    try:
        font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    # Centrer le texte
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    position = ((800 - text_width) // 2, (400 - text_height) // 2)
    draw.text(position, text, fill=text_color, font=font)
    
    img.save(filename)
    return filename

def generate_word_document():
    """Génère le document Word complet"""
    doc = Document()
    
    # Configuration des marges et du style
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # === PAGE DE GARDE ===
    title = doc.add_heading(CONTENT['titre'], 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_format = title.runs[0].font
    title_format.size = Pt(20)
    title_format.bold = True
    title_format.color.rgb = RGBColor(0, 51, 102)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Informations de présentation
    info_para = doc.add_paragraph()
    info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_run = info_para.add_run("Exposé présenté par :\n\n")
    info_run.font.size = Pt(14)
    info_run.font.bold = True
    
    presenters = doc.add_paragraph()
    presenters.alignment = WD_ALIGN_PARAGRAPH.CENTER
    presenters_run = presenters.add_run("[Votre Nom] et Achraf\n\n")
    presenters_run.font.size = Pt(12)
    
    class_info = doc.add_paragraph()
    class_info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    class_run = class_info.add_run("Première année de Baccalauréat\n\n")
    class_run.font.size = Pt(12)
    
    teacher = doc.add_paragraph()
    teacher.alignment = WD_ALIGN_PARAGRAPH.CENTER
    teacher_run = teacher.add_run("Sous la direction de :\nMadame Fatima Zahrae El Maamoui")
    teacher_run.font.size = Pt(12)
    teacher_run.font.italic = True
    
    add_page_break(doc)
    
    # === REMERCIEMENTS ===
    thanks_heading = doc.add_heading('Remerciements', 1)
    thanks_heading.runs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    thanks_para = doc.add_paragraph(CONTENT['remerciements_debut'])
    thanks_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    add_page_break(doc)
    
    # === INTRODUCTION ===
    intro_heading = doc.add_heading('Introduction', 1)
    intro_heading.runs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    intro_para = doc.add_paragraph(CONTENT['introduction'])
    intro_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    add_page_break(doc)
    
    # === CRÉATION DES IMAGES ILLUSTRATIVES ===
    images_dir = '/vercel/sandbox/expose_msid/images'
    os.makedirs(images_dir, exist_ok=True)
    
    # Image pour le Msid
    msid_img = create_simple_image(
        f'{images_dir}/msid.png',
        'المسيد\nMsid',
        (240, 248, 255),  # Bleu clair
        (0, 51, 102)      # Bleu foncé
    )
    
    # Image pour l'école moderne
    modern_img = create_simple_image(
        f'{images_dir}/ecole_moderne.png',
        'École Moderne',
        (245, 255, 250),  # Vert clair
        (0, 100, 0)       # Vert foncé
    )
    
    # Image pour la complémentarité
    complement_img = create_simple_image(
        f'{images_dir}/complementarite.png',
        'Tradition + Modernité',
        (255, 250, 240),  # Orange clair
        (139, 69, 19)     # Marron
    )
    
    # === CONTENU PRINCIPAL ===
    for section in CONTENT['sections']:
        # Titre de section principale
        section_heading = doc.add_heading(section['titre'], 1)
        section_heading.runs[0].font.color.rgb = RGBColor(0, 51, 102)
        
        # Ajouter l'image appropriée
        if 'Msid' in section['titre'] and 'Traditionnelle' in section['titre']:
            doc.add_picture(msid_img, width=Inches(4))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
        elif 'École Moderne' in section['titre']:
            doc.add_picture(modern_img, width=Inches(4))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
        elif 'Comparaison' in section['titre'] or 'Complémentarité' in section['titre']:
            doc.add_picture(complement_img, width=Inches(4))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
        
        # Sous-sections
        for sous_section in section['sous_sections']:
            # Titre de sous-section
            subsection_heading = doc.add_heading(sous_section['titre'], 2)
            subsection_heading.runs[0].font.color.rgb = RGBColor(51, 102, 153)
            
            # Contenu
            content_para = doc.add_paragraph(sous_section['contenu'])
            content_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            
            doc.add_paragraph()
        
        add_page_break(doc)
    
    # === ACTIVITÉ INTERACTIVE ===
    activity_heading = doc.add_heading('Activité Interactive', 1)
    activity_heading.runs[0].font.color.rgb = RGBColor(204, 0, 0)
    
    activity_title = doc.add_heading(CONTENT['activite']['titre'], 2)
    activity_title.runs[0].font.color.rgb = RGBColor(204, 0, 0)
    
    activity_para = doc.add_paragraph(CONTENT['activite']['description'])
    activity_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    # Tableau pour les objectifs
    doc.add_paragraph()
    obj_heading = doc.add_paragraph()
    obj_run = obj_heading.add_run('Objectifs de l\'activité :')
    obj_run.font.bold = True
    obj_run.font.size = Pt(12)
    
    table = doc.add_table(rows=len(CONTENT['activite']['objectifs']) + 1, cols=2)
    table.style = 'Light Grid Accent 1'
    
    # En-tête
    header_cells = table.rows[0].cells
    header_cells[0].text = 'N°'
    header_cells[1].text = 'Objectif'
    
    for cell in header_cells:
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Contenu
    for idx, objectif in enumerate(CONTENT['activite']['objectifs'], 1):
        row_cells = table.rows[idx].cells
        row_cells[0].text = str(idx)
        row_cells[1].text = objectif
        row_cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    add_page_break(doc)
    
    # === CONCLUSION ===
    conclusion_heading = doc.add_heading('Conclusion', 1)
    conclusion_heading.runs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    conclusion_para = doc.add_paragraph(CONTENT['conclusion'])
    conclusion_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    add_page_break(doc)
    
    # === REMERCIEMENTS FINAUX ===
    final_thanks_heading = doc.add_heading('Remerciements', 1)
    final_thanks_heading.runs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    final_thanks_para = doc.add_paragraph(CONTENT['remerciements_fin'])
    final_thanks_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # === SAUVEGARDE ===
    output_path = '/vercel/sandbox/expose_msid/output/Expose_Msid_Ecole_Moderne.docx'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    
    print(f"✓ Document Word créé avec succès : {output_path}")
    return output_path

if __name__ == "__main__":
    generate_word_document()
