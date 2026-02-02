from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white
import io
from .pdf_ws import wrap_text  # Utilise la fonction existante

def generer_rapport_complet(data):
    """Génère un rapport complet avec toutes les pages"""
    buffer = io.BytesIO()
    width, height = A4
    
    c = canvas.Canvas(buffer, pagesize=A4)
    
    # === PAGE 1 : PAGE DE GARDE ===
    # Utilise la fonction existante mais adaptée pour le canvas
    generer_page_garde_adaptee(c, data, width, height)
    c.showPage()
    
    # === PAGE 2 : REMERCIEMENTS ===
    if data.get('remerciements'):
        generer_page_remerciements(c, data, width, height)
        c.showPage()
    
    # === PAGE 3 : TABLE DES MATIÈRES ===
    generer_page_sommaire(c, data, width, height)
    c.showPage()
    
    # === PAGE 4 : INTRODUCTION ===
    if data.get('introduction'):
        generer_page_introduction(c, data, width, height)
        c.showPage()
    
    # === PAGE 5 : PRÉSENTATION ENTREPRISE ===
    if data.get('presentation_entreprise'):
        generer_page_presentation_entreprise(c, data, width, height)
        c.showPage()
    
    # === PAGES 6+ : DESCRIPTION DU PROJET ===
    if data.get('description_projet'):
        generer_page_description_projet(c, data, width, height)
        c.showPage()
    
    # === DERNIÈRE PAGE : CONCLUSION ===
    if data.get('conclusion'):
        generer_page_conclusion(c, data, width, height)
    
    # Sauvegarder le PDF (PAS DE PAGE ANNEXES)
    c.save()
    buffer.seek(0)
    return buffer.getvalue()

def generer_page_garde_adaptee(c, data, width, height):
    """Version adaptée de ta page de garde pour le canvas"""
    # === 1. EN-TÊTE (Institution seulement) ===
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    institution = data.get('institution', 'Université').upper()
    c.drawCentredString(width/2, height-60, institution)
    
    # Ligne de séparation épaisse
    c.setStrokeColor(black)
    c.setLineWidth(2)
    c.line(50, height-90, width-50, height-90)
    
    # === 2. TYPE DE DOCUMENT ===
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 24)
    doc_type = data.get('type_document', 'MÉMOIRE DE STAGE').upper()
    c.drawCentredString(width/2, height-150, doc_type)
    
    # Sous-titre "Présenté pour..."
    c.setFillColor(black)
    c.setFont("Helvetica", 12)
    c.drawCentredString(width/2, height-185, "Présenté pour l'obtention du diplôme de")
    
    # Diplôme
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width/2, height-210, data.get('diplome', 'Diplôme d\'Ingénieur'))
    
    # Filière
    c.setFillColor(black)
    c.setFont("Helvetica", 11)
    c.drawCentredString(width/2, height-240, f"Filière : {data.get('filiere', 'Filière non spécifiée').upper()}")
    
    # Ligne de séparation fine
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-260, width-50, height-260)
    
    # === 3. SUJET ===
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width/2, height-290, "SUJET")
    
    sujet = data.get('sujet', 'Sujet non spécifié')
    c.setFillColor(black)
    c.setFont("Helvetica", 12)
    
    lines = wrap_text(sujet, 60)
    y_position = height-315
    for line in lines:
        c.drawCentredString(width/2, y_position, line)
        y_position -= 20
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, y_position-10, width-50, y_position-10)
    
    # === 4. INFORMATIONS ÉTUDIANT ===
    info_y = y_position - 40
    infos = [
        ("Réalisé par :", data.get('nom_etudiant', 'Non spécifié').upper()),
    ]
    
    if data.get('entreprise'):
        infos.append(("Entreprise :", data.get('entreprise')))
    
    if data.get('duree'):
        infos.append(("Durée :", data.get('duree')))
    
    if data.get('date_soutenance'):
        infos.append(("Soutenu le :", data.get('date_soutenance')))
    
    c.setFillColor(black)
    c.setFont("Helvetica", 16)
    
    for label, valeur in infos:
        c.drawString(100, info_y, f"• {label} {valeur}")
        info_y -= 25
    
    # === 5. SECTION JURY ET ENCADREMENT ===
    jury_section_y = info_y - 50
    encadrement_section_y = info_y - 50
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, info_y-20, width-50, info_y-20)
    
    section_width = (width - 100) / 2
    left_x = 50
    right_x = width/2 + 25
    
    # === JURY À GAUCHE ===
    jury = data.get('jury', [])
    if jury:
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(left_x, jury_section_y, "COMPOSITION DU JURY")
        
        c.setStrokeColor(black)
        c.setLineWidth(0.5)
        c.line(left_x, jury_section_y-5, left_x + section_width - 25, jury_section_y-5)
        
        jury_y = jury_section_y - 30
        for membre in jury:
            c.setFillColor(black)
            c.setFont("Helvetica", 16)
            c.drawString(left_x + 10, jury_y, f"• {membre}")
            jury_y -= 20
    
    # === ENCADREMENT À DROITE ===
    encadrants_y = encadrement_section_y
    
    if data.get('encadrant') or data.get('maitre_stage'):
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(right_x, encadrants_y, "ENCADREMENT")
        
        c.setStrokeColor(black)
        c.setLineWidth(0.5)
        c.line(right_x, encadrants_y-5, right_x + section_width - 25, encadrants_y-5)
        
        encadrants_y -= 30
        
        if data.get('encadrant'):
            c.setFillColor(black)
            c.setFont("Helvetica", 16)
            c.drawString(right_x + 10, encadrants_y, f"Encadrant académique :")
            c.drawString(right_x + 10, encadrants_y - 15, f"{data.get('encadrant').upper()}")
            encadrants_y -= 40
        
        if data.get('maitre_stage'):
            c.setFillColor(black)
            c.setFont("Helvetica", 16)
            c.drawString(right_x + 10, encadrants_y, f"Maître de stage :")
            c.drawString(right_x + 10, encadrants_y - 15, f"{data.get('maitre_stage').upper()}")
    
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width/2, 100, f"Année universitaire : {data.get('annee_universitaire', 'Non spécifiée')}")
    
    # Cadre autour de la page
    c.setStrokeColor(black)
    c.setLineWidth(0.5)
    c.rect(20, 20, width-40, height-40, stroke=1, fill=0)

def generer_page_remerciements(c, data, width, height):
    """Génère la page des remerciements"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "REMERCIEMENTS")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    remerciements = data.get('remerciements', '')
    if remerciements:
        c.setFillColor(black)
        c.setFont("Helvetica", 12)
        
        lines = wrap_text(remerciements, 80)
        y_position = height-130
        
        for line in lines:
            if y_position < 50:
                break
            c.drawString(60, y_position, line)
            y_position -= 20

def generer_page_sommaire(c, data, width, height):
    """Génère la table des matières"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "TABLE DES MATIÈRES")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    # Calcul des pages (sans annexes)
    page_num = 2
    sections = []
    
    if data.get('remerciements'):
        sections.append(("REMERCIEMENTS", str(page_num)))
        page_num += 1
    
    sections.append(("INTRODUCTION", str(page_num)))
    page_num += 1
    
    if data.get('presentation_entreprise'):
        sections.append(("PRÉSENTATION DE L'ENTREPRISE", str(page_num)))
        page_num += 1
    
    if data.get('description_projet'):
        sections.append(("DESCRIPTION DU PROJET", str(page_num)))
        page_num += 1
    
    if data.get('conclusion'):
        sections.append(("CONCLUSION", str(page_num)))
    
    c.setFillColor(black)
    c.setFont("Helvetica", 14)
    y_position = height-130
    
    for titre, page in sections:
        c.drawString(60, y_position, titre)
        
        # Points de suite
        dot_line = "." * (70 - len(titre) - len(page))
        c.drawString(60 + len(titre) * 8, y_position, dot_line)
        
        # Numéro de page
        c.drawString(width - 100, y_position, page)
        
        y_position -= 30
        if y_position < 100:
            break

def generer_page_introduction(c, data, width, height):
    """Génère la page d'introduction"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "INTRODUCTION")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    introduction = data.get('introduction', '')
    if introduction:
        c.setFillColor(black)
        c.setFont("Helvetica", 12)
        
        paragraphs = introduction.split('\n\n')
        y_position = height-130
        
        for paragraph in paragraphs[:3]:  # Limite à 3 paragraphes
            lines = wrap_text(paragraph, 80)
            
            for line in lines:
                if y_position < 50:
                    return
                c.drawString(60, y_position, line)
                y_position -= 20
            
            y_position -= 10  # Espace entre paragraphes

def generer_page_presentation_entreprise(c, data, width, height):
    """Génère la page de présentation de l'entreprise"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "PRÉSENTATION DE L'ENTREPRISE")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    presentation = data.get('presentation_entreprise', '')
    if presentation:
        c.setFillColor(black)
        c.setFont("Helvetica", 12)
        
        paragraphs = presentation.split('\n\n')
        y_position = height-130
        
        for paragraph in paragraphs[:3]:  # Limite à 3 paragraphes
            lines = wrap_text(paragraph, 80)
            
            for line in lines:
                if y_position < 50:
                    return
                c.drawString(60, y_position, line)
                y_position -= 20
            
            y_position -= 10

def generer_page_description_projet(c, data, width, height):
    """Génère la page de description du projet"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "DESCRIPTION DU PROJET")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    description = data.get('description_projet', '')
    if description:
        c.setFillColor(black)
        c.setFont("Helvetica", 12)
        
        # Prendre seulement les premiers paragraphes pour éviter le débordement
        paragraphs = description.split('\n\n')
        y_position = height-130
        
        for paragraph in paragraphs[:4]:  # Limite à 4 paragraphes
            lines = wrap_text(paragraph, 80)
            
            for line in lines:
                if y_position < 50:
                    return
                c.drawString(60, y_position, line)
                y_position -= 20
            
            y_position -= 10

def generer_page_conclusion(c, data, width, height):
    """Génère la page de conclusion"""
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width/2, height-80, "CONCLUSION")
    
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, height-100, width-50, height-100)
    
    conclusion = data.get('conclusion', '')
    if conclusion:
        c.setFillColor(black)
        c.setFont("Helvetica", 12)
        
        paragraphs = conclusion.split('\n\n')
        y_position = height-130
        
        for paragraph in paragraphs[:3]:  # Limite à 3 paragraphes
            lines = wrap_text(paragraph, 80)
            
            for line in lines:
                if y_position < 50:
                    return
                c.drawString(60, y_position, line)
                y_position -= 20
            
            y_position -= 10