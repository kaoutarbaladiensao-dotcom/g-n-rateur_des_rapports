from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white
from reportlab.lib.utils import ImageReader
import io
import textwrap

def generer_pdf_page_garde(data):
    """Génère un PDF professionnel avec ReportLab en noir et blanc"""
    buffer = io.BytesIO()
    width, height = A4
    
    c = canvas.Canvas(buffer, pagesize=A4)
    
    # === 1. EN-TÊTE (Institution seulement) ===
    # Institution en haut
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
    # Titre "SUJET"
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width/2, height-290, "SUJET")
    
    # Sujet du mémoire (avec retour à la ligne automatique)
    sujet = data.get('sujet', 'Sujet non spécifié')
    c.setFillColor(black)
    c.setFont("Helvetica", 12)
    
    # Découper le sujet en lignes
    lines = wrap_text(sujet, 60)
    
    y_position = height-315
    for line in lines:
        c.drawCentredString(width/2, y_position, line)
        y_position -= 20
    
    # Ligne de séparation
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, y_position-10, width-50, y_position-10)
    
    # === 4. INFORMATIONS ÉTUDIANT ===
    info_y = y_position - 40
    
    # Liste des informations
    infos = [
        ("Réalisé par :", data.get('nom_etudiant', 'Non spécifié').upper()),
    ]
    
    if data.get('entreprise'):
        infos.append(("Entreprise :", data.get('entreprise')))
    
    if data.get('duree'):
        infos.append(("Durée :", data.get('duree')))
    
    if data.get('date_soutenance'):
        infos.append(("Soutenu le :", data.get('date_soutenance')))
    
   
    
    # Dessiner les informations
    c.setFillColor(black)
    c.setFont("Helvetica", 16)
    
    for label, valeur in infos:
        c.drawString(100, info_y, f"• {label} {valeur}")
        info_y -= 25
    
    # === 5. SECTION JURY ET ENCADREMENT CÔTE À CÔTE ===
    jury_section_y = info_y - 50
    encadrement_section_y = info_y - 50
    
    # Ligne de séparation avant les sections
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.line(50, info_y-20, width-50, info_y-20)
    
    # Calcul des positions
    section_width = (width - 100) / 2  # Moitié de la page pour chaque section
    left_x = 50  # Début de la section gauche
    right_x = width/2 + 25  # Début de la section droite
    
    # === JURY À GAUCHE ===
    jury = data.get('jury', [])
    if jury:
        # Titre Jury
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(left_x, jury_section_y, "COMPOSITION DU JURY")
        
        # Ligne sous le titre
        c.setStrokeColor(black)
        c.setLineWidth(0.5)
        c.line(left_x, jury_section_y-5, left_x + section_width - 25, jury_section_y-5)
        
        # Liste des membres du jury
        jury_y = jury_section_y - 30
        for membre in jury:
            c.setFillColor(black)
            c.setFont("Helvetica", 16)
            c.drawString(left_x + 10, jury_y, f"• {membre}")
            jury_y -= 20
    
    # === ENCADREMENT À DROITE ===
    encadrants_y = encadrement_section_y
    
    if data.get('encadrant') or data.get('maitre_stage'):
        # Titre Encadrement
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(right_x, encadrants_y, "ENCADREMENT")
        
        # Ligne sous le titre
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
    c.drawCentredString(width/2, height-715, data.get('annee_universitaire', 'Non spécifiée'))
    
    
    # === 6. CADRE AUTOUR DE LA PAGE (optionnel) ===
    c.setStrokeColor(black)
    c.setLineWidth(0.5)
    c.rect(20, 20, width-40, height-40, stroke=1, fill=0)
    
    # === 7. SAUVEGARDER LE PDF ===
    c.showPage()
    c.save()
    
    buffer.seek(0)
    return buffer.getvalue()

def wrap_text(text, max_chars):
    """Découpe un texte en lignes selon un nombre maximum de caractères"""
    words = text.split()
    lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        if current_length + len(word) + 1 <= max_chars:
            current_line.append(word)
            current_length += len(word) + 1
        else:
            lines.append(' '.join(current_line))
            current_line = [word]
            current_length = len(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines

def generer_pdf_erreur(message):
    """Génère un PDF d'erreur simple en noir et blanc"""
    buffer = io.BytesIO()
    width, height = A4
    
    c = canvas.Canvas(buffer, pagesize=A4)
    
    # Titre erreur
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width/2, height/2 + 50, "⚠️ ERREUR DE GÉNÉRATION")
    
    # Message
    c.setFillColor(black)
    c.setFont("Helvetica", 12)
    
    # Découper le message
    lines = wrap_text(message, 70)
    y_position = height/2
    
    for line in lines:
        c.drawCentredString(width/2, y_position, line)
        y_position -= 20
    
    c.showPage()
    c.save()
    
    buffer.seek(0)
    return buffer.getvalue()