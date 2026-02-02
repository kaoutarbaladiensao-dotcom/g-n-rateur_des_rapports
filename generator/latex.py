from datetime import datetime

def generer_page_garde(data):
    """
    Génère uniquement le code LaTeX pour une page de garde académique en noir et blanc
    """
    # Récupération des données avec valeurs par défaut
    institution = data.get('institution', 'Université')
    filiere = data.get('filiere', 'Filière')
    type_doc = data.get('type_document', 'Mémoire')
    diplome = data.get('diplome', 'Diplôme')
    nom = data.get('nom_etudiant', 'Prénom NOM').upper()
    entreprise = data.get('entreprise', '')
    sujet = data.get('sujet', 'Sujet du mémoire')
    encadrant = data.get('encadrant', '')
    maitre_stage = data.get('maitre_stage', '')
    jury = data.get('jury', [])
    annee = data.get('annee_universitaire', f"{datetime.now().year-1}-{datetime.now().year}")
    date_soutenance = data.get('date_soutenance', '')
    duree = data.get('duree', '')
    
    # Construction du LaTeX en noir et blanc
    latex = f"""\\documentclass[12pt,a4paper]{{article}}
\\usepackage[utf8]{{inputenc}}
\\usepackage[french]{{babel}}
\\usepackage{{geometry}}
\\usepackage{{graphicx}}
\\usepackage{{fancyhdr}}

\\geometry{{left=2.5cm, right=2.5cm, top=2.5cm, bottom=2.5cm}}
\\pagestyle{{empty}}

\\begin{{document}}

\\begin{{center}}
    \\vspace*{{1cm}}
    
    % Institution seulement
    {{\\Huge \\textbf{{{institution.upper()}}}}} \\\\
    \\vspace{{0.5cm}}
    
    % Ligne de séparation
    \\rule{{\\textwidth}}{{2pt}}
    \\vspace{{1cm}}
    
    % Type de document
    {{\\Huge \\textbf{{{type_doc.upper()}}}}} \\\\
    \\vspace{{0.5cm}}
    
    % Diplôme
    Présenté pour l'obtention du diplôme de \\\\
    {{\\Large \\textbf{{{diplome}}}}} \\\\
    \\vspace{{0.5cm}}
    
    % Filière
    Filière : {{\\large \\textbf{{{filiere.upper()}}}}} \\\\
    \\vspace{{1cm}}
    
    % Ligne de séparation
    \\rule{{0.8\\textwidth}}{{1pt}}
    \\vspace{{1cm}}
    
    % Sujet
    {{\\Large \\textbf{{SUJET}}}} \\\\
    \\vspace{{0.3cm}}
    \\fbox{{\\parbox{{0.9\\textwidth}}{{\\centering\\Large\\textbf{{{sujet}}}}}}} \\\\
    \\vspace{{1cm}}
    
    % Ligne de séparation
    \\rule{{0.8\\textwidth}}{{1pt}}
    \\vspace{{1cm}}
    
    % Informations étudiant
    \\begin{{minipage}}{{0.8\\textwidth}}
        \\begin{{flushleft}}
            \\large
            \\textbf{{Réalisé par :}} {nom} \\\\
"""
    
    if entreprise:
        latex += f"            \\textbf{{Entreprise :}} {entreprise} \\\\\n"
    
    if duree:
        latex += f"            \\textbf{{Durée :}} {duree} \\\\\n"
    
    if date_soutenance:
        latex += f"            \\textbf{{Soutenu le :}} {date_soutenance} \\\\\n"
    
    latex += f"""            \\textbf{{Année universitaire :}} {annee}
        \\end{{flushleft}}
    \\end{{minipage}}
    
    \\vspace{{1.5cm}}
    
    % Ligne de séparation avant sections
    \\rule{{0.8\\textwidth}}{{1pt}}
    \\vspace{{0.5cm}}
"""
    
    # Sections côte à côte (Jury gauche, Encadrement droite)
    latex += """    % Sections côte à côte
    \\begin{minipage}[t]{0.45\\textwidth}
        \\begin{flushleft}
"""
    
    # Jury à gauche
    if jury:
        latex += """            {\\Large \\textbf{COMPOSITION DU JURY}} \\\\
            \\vspace{0.3cm}
"""
        for membre in jury:
            latex += f"            • {membre} \\\\\n"
    
    latex += """        \\end{flushleft}
    \\end{minipage}
    \\hfill
    \\begin{minipage}[t]{0.45\\textwidth}
        \\begin{flushleft}
"""
    
    # Encadrement à droite
    if encadrant or maitre_stage:
        latex += """            {\\Large \\textbf{ENCADREMENT}} \\\\
            \\vspace{0.3cm}
"""
        if encadrant:
            latex += f"            \\textbf{{Encadrant académique :}} \\\\\n"
            latex += f"            {encadrant} \\\\\n"
            latex += "            \\vspace{0.3cm}\n"
        
        if maitre_stage:
            latex += f"            \\textbf{{Maître de stage :}} \\\\\n"
            latex += f"            {maitre_stage} \\\\\n"
    
    latex += """        \\end{flushleft}
    \\end{minipage}
    
\\end{{center}}

\\end{{document}}"""
    
    return latex