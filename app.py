import streamlit as st
from datetime import datetime
from generator.latex import generer_page_garde
from generator.pdf_ws import generer_pdf_page_garde
from generator.rapport_complet import generer_rapport_complet

# Configuration de la page
st.set_page_config(
    page_title="Générateur de Rapports Académiques",
    layout="centered",
    page_icon="📚"
)

# CSS personnalisé en noir et blanc
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #000000;
        padding: 10px 0;
        font-size: 2em;
        font-family: 'Times New Roman', serif;
    }
    .stButton>button {
        font-weight: bold;
        border: 2px solid #000000;
        padding: 12px 24px;
        border-radius: 4px;
        width: 100%;
        font-family: 'Times New Roman', serif;
    }
    .btn-page-garde {
        background-color: #ffffff;
        color: #000000;
    }
    .btn-rapport-complet {
        background-color: #000000;
        color: white;
    }
    .btn-reset {
        background-color: #f5f5f5;
        color: #000000;
    }
    .stButton>button:hover {
        opacity: 0.9;
    }
    .form-container {
        background: #ffffff;
        padding: 25px;
        border-radius: 4px;
        border: 2px solid #000000;
        font-family: 'Times New Roman', serif;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border: 1px solid #000000;
    }
    .stSelectbox>div>div>select {
        border: 1px solid #000000;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #000000;
        font-family: 'Times New Roman', serif;
    }
    label {
        color: #000000;
        font-weight: bold;
        font-family: 'Times New Roman', serif;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f5f5f5;
        padding: 8px;
        border-radius: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 4px;
        padding: 10px 20px;
        background-color: white;
        border: 1px solid #000000;
    }
    .stTabs [aria-selected="true"] {
        background-color: #000000 !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

def afficher_apercu_latex(latex_code, data):
    """Affiche un aperçu plus détaillé du LaTeX généré"""
    st.markdown("### 📝 Code LaTeX généré")
    
    with st.expander("Voir le code source LaTeX"):
        st.code(latex_code, language="latex")
    
    st.markdown("### 👁️ Aperçu visuel")
    
    # Aperçu HTML stylisé en noir et blanc
    apercu_html = f"""
    <div style="
        border: 3px solid #000000;
        padding: 40px;
        margin: 20px auto;
        max-width: 800px;
        font-family: 'Times New Roman', serif;
        background: white;
        text-align: center;
    ">
        <!-- Institution seulement (pas de pays) -->
        <h1 style="color: #000000; font-size: 28px; margin: 0 0 20px 0; font-weight: bold;">
            {data.get('institution', 'Université').upper()}
        </h1>
        
        <div style="border-bottom: 3px solid #000000; margin: 20px 0 30px 0;"></div>
        
        <!-- Type de document -->
        <h2 style="color: #000000; font-size: 32px; margin: 30px 0; text-transform: uppercase;">
            {data.get('type_document', 'MÉMOIRE DE STAGE')}
        </h2>
        
        <!-- Diplôme -->
        <p style="color: #000000; font-size: 16px; margin: 20px 0;">
            Présenté pour l'obtention du diplôme de<br>
            <strong style="font-size: 18px;">{data.get('diplome', 'Diplôme d\'Ingénieur')}</strong>
        </p>
        
        <!-- Filière -->
        <p style="color: #000000; font-size: 14px; margin: 20px 0;">
            Filière : <strong>{data.get('filiere', 'Filière').upper()}</strong>
        </p>
        
        <div style="border-bottom: 1px solid #000000; margin: 30px 0;"></div>
        
        <!-- Sujet -->
        <h3 style="color: #000000; font-size: 18px; margin: 20px 0; text-decoration: underline;">
            SUJET
        </h3>
        <p style="color: #000000; font-size: 16px; font-weight: bold; margin: 20px 0; line-height: 1.4;">
            {data.get('sujet', 'Sujet du mémoire')}
        </p>
        
        <div style="border-bottom: 1px solid #000000; margin: 30px 0;"></div>
        
        <!-- Informations étudiant -->
        <div style="text-align: left; margin: 30px 0;">
            <p style="color: #000000; margin: 10px 0;"><strong>• Réalisé par :</strong> {data.get('nom_etudiant', 'Prénom NOM').upper()}</p>
            {"<p style='color: #000000; margin: 10px 0;'><strong>• Entreprise :</strong> " + data.get('entreprise', '') + "</p>" if data.get('entreprise') else ""}
            {"<p style='color: #000000; margin: 10px 0;'><strong>• Durée :</strong> " + data.get('duree', '') + "</p>" if data.get('duree') else ""}
            {"<p style='color: #000000; margin: 10px 0;'><strong>• Soutenu le :</strong> " + data.get('date_soutenance', '') + "</p>" if data.get('date_soutenance') else ""}
            <p style="color: #000000; margin: 10px 0;"><strong>• Année universitaire :</strong> {data.get('annee_universitaire', f'{datetime.now().year-1}-{datetime.now().year}')}</p>
        </div>
        
        <!-- Jury -->
        {"<div style='margin: 40px 0;'><h4 style='color: #000000; font-size: 16px; margin: 20px 0; text-decoration: underline;'>COMPOSITION DU JURY</h4>" if data.get('jury') else ""}
        {"<div style='text-align: left;'>" if data.get('jury') else ""}
        {''.join([f"<p style='color: #000000; margin: 8px 0;'>• {membre}</p>" for membre in data.get('jury', [])])}
        {"</div></div>" if data.get('jury') else ""}
        
        <!-- Encadrants -->
        {"<div style='margin: 40px 0;'><h4 style='color: #000000; font-size: 16px; margin: 20px 0; text-decoration: underline;'>ENCADREMENT</h4>" if data.get('encadrant') or data.get('maitre_stage') else ""}
        {"<div style='text-align: left;'>" if data.get('encadrant') or data.get('maitre_stage') else ""}
        {f"<p style='color: #000000; margin: 8px 0;'><strong>Encadrant académique :</strong> {data.get('encadrant', '')}</p>" if data.get('encadrant') else ""}
        {f"<p style='color: #000000; margin: 8px 0;'><strong>Maître de stage :</strong> {data.get('maitre_stage', '')}</p>" if data.get('maitre_stage') else ""}
        {"</div></div>" if data.get('encadrant') or data.get('maitre_stage') else ""}
        
        <div style="border-top: 1px solid #000000; margin-top: 40px; padding-top: 10px;">
            <p style="color: #666666; font-size: 10px; font-style: italic;">
                Page de garde générée automatiquement
            </p>
        </div>
    </div>
    """
    
    st.markdown(apercu_html, unsafe_allow_html=True)

# En-tête
st.markdown("<h1 class='main-title'>📚 Générateur de Rapports Académiques</h1>", unsafe_allow_html=True)
st.markdown("Créez des pages de garde et rapports complets pour vos mémoires et stages")

# Initialisation des variables de session
if 'form_data' not in st.session_state:
    st.session_state.form_data = {}

# Formulaire principal
with st.form("form_principal"):
    st.markdown("<div class='form-container'>", unsafe_allow_html=True)
    
    # Onglets pour organiser le formulaire
    tab1, tab2 = st.tabs(["📄 Page de Garde", "📝 Contenu du Rapport"])
    
    with tab1:
        st.markdown("### 🏛️ Informations de l'Institution")
        
        institution = st.text_input(
            "Nom de l'université/école *",
            placeholder="Ex: École Nationale des Sciences Appliquées Oujda",
            help="Le nom complet de votre institution"
        )
        
        st.markdown("### 🎓 Informations académiques")
        
        col1, col2 = st.columns(2)
        
        with col1:
            nom_etudiant = st.text_input(
                "Nom de l'étudiant *",
                placeholder="Prénom NOM"
            )
            
            filiere = st.text_input(
                "Filière/Spécialité *",
                placeholder="Ex: Génie Informatique"
            )
        
        with col2:
            type_document = st.selectbox(
                "Type de document *",
                ["Mémoire de Stage", "Rapport de Stage", "Mémoire de Fin d'Études", "Thèse", "Projet de Fin d'Études"]
            )
            
            diplome = st.text_input(
                "Diplôme visé *",
                placeholder="Ex: Diplôme d'Ingénieur d'État"
            )
        
        st.markdown("### 🏢 Informations professionnelles")
        
        entreprise = st.text_input(
            "Entreprise/organisation",
            placeholder="Ex: Capgemini, Google, Ministère..."
        )
        
        sujet = st.text_area(
            "Sujet du stage/mémoire *",
            placeholder="Ex: Développement d'une application web pour la gestion des ressources humaines",
            height=80
        )
        
        st.markdown("### 👥 Encadrement et jury")
        
        col3, col4 = st.columns(2)
        
        with col3:
            encadrant = st.text_input(
                "Encadrant académique",
                placeholder="Nom de l'encadrant"
            )
            
            maitre_stage = st.text_input(
                "Maître de stage",
                placeholder="Nom du superviseur en entreprise"
            )
        
        with col4:
            jury1 = st.text_input("Membre du jury 1", placeholder="Pr. Nom Prénom")
            jury2 = st.text_input("Membre du jury 2", placeholder="Pr. Nom Prénom")
            jury3 = st.text_input("Membre du jury 3", placeholder="Pr. Nom Prénom")
        
        st.markdown("### 📅 Informations temporelles")
        
        col5, col6 = st.columns(2)
        
        with col5:
            annee_universitaire = st.text_input(
                "Année universitaire *",
                value=f"{datetime.now().year-1}-{datetime.now().year}",
                placeholder="Ex: 2023-2024"
            )
            
            duree = st.text_input(
                "Durée du stage",
                placeholder="Ex: 2 mois"
            )
        
        with col6:
            date_soutenance = st.text_input(
                "Date de soutenance",
                placeholder="Ex: 15 Juillet 2024"
            )
    
    with tab2:
        st.info("💡 Remplissez ces sections pour générer un rapport complet. Laissez vide si vous ne voulez que la page de garde.")
        
        remerciements = st.text_area(
            "Remerciements",
            height=150,
            placeholder="Je tiens à exprimer ma gratitude à toutes les personnes qui ont contribué à la réalisation de ce stage...",
            help="Remerciez votre encadrant, maître de stage, famille, etc."
        )
        
        introduction = st.text_area(
            "Introduction",
            height=200,
            placeholder="Ce rapport présente le travail réalisé lors de mon stage au sein de l'entreprise...",
            help="Présentez le contexte, les objectifs et l'organisation du stage"
        )
        
        presentation_entreprise = st.text_area(
            "Présentation de l'entreprise",
            height=200,
            placeholder="L'entreprise X est spécialisée dans le domaine du développement informatique...",
            help="Décrivez l'entreprise, ses activités, son organisation"
        )
        
        description_projet = st.text_area(
            "Description détaillée du projet",
            height=300,
            placeholder="Le projet consistait à développer une application web de gestion...\n\nJ'ai utilisé les technologies suivantes...\n\nLes principales étapes étaient...",
            help="Décrivez en détail le projet réalisé, les technologies utilisées, les méthodes de travail"
        )
        
        conclusion = st.text_area(
            "Conclusion",
            height=200,
            placeholder="Ce stage m'a permis d'acquérir de nouvelles compétences techniques et professionnelles...",
            help="Faites le bilan du stage, les compétences acquises, les perspectives"
        )
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Boutons d'action
    st.markdown("---")
    col_btn1, col_btn2, col_btn3 = st.columns(3)
    
    with col_btn1:
        generer_page_garde_btn = st.form_submit_button(
            "📄 Page de Garde",
            use_container_width=True,
            help="Génère uniquement la page de garde"
        )
    
    with col_btn2:
        generer_rapport_complet_btn = st.form_submit_button(
            "📚 Rapport Complet",
            use_container_width=True,
            type="primary",
            help="Génère le rapport complet avec toutes les pages"
        )
    
    with col_btn3:
        reinitialiser = st.form_submit_button(
            "🔄 Réinitialiser",
            use_container_width=True,
            type="secondary"
        )

# Réinitialisation
if reinitialiser:
    st.session_state.form_data = {}
    st.rerun()

# Traitement après soumission du formulaire
if generer_page_garde_btn or generer_rapport_complet_btn:
    # Validation des champs obligatoires
    required_fields = [
        institution, nom_etudiant, filiere, type_document, diplome, sujet, annee_universitaire
    ]
    
    required_names = [
        "Institution", "Nom de l'étudiant", "Filière", "Type de document", 
        "Diplôme", "Sujet", "Année universitaire"
    ]
    
    missing_fields = []
    for field, name in zip(required_fields, required_names):
        if not field or str(field).strip() == "":
            missing_fields.append(name)
    
    if missing_fields:
        st.error(f"❌ Veuillez remplir tous les champs obligatoires (*)")
        st.error(f"**Champs manquants :** {', '.join(missing_fields)}")
        st.stop()
    
    # Préparation des données
    form_data = {
        "institution": institution,
        "nom_etudiant": nom_etudiant,
        "filiere": filiere,
        "type_document": type_document,
        "diplome": diplome,
        "entreprise": entreprise,
        "sujet": sujet,
        "encadrant": encadrant,
        "maitre_stage": maitre_stage,
        "jury": [j for j in [jury1, jury2, jury3] if j],
        "annee_universitaire": annee_universitaire,
        "date_soutenance": date_soutenance,
        "duree": duree,
        "remerciements": remerciements if 'remerciements' in locals() else "",
        "introduction": introduction if 'introduction' in locals() else "",
        "presentation_entreprise": presentation_entreprise if 'presentation_entreprise' in locals() else "",
        "description_projet": description_projet if 'description_projet' in locals() else "",
        "conclusion": conclusion if 'conclusion' in locals() else ""
    }
    
    # Sauvegarde dans la session
    st.session_state.form_data = form_data
    
    # Génération selon le bouton cliqué
    if generer_page_garde_btn:
        # Génération de la page de garde seule
        with st.spinner("🖨️ Génération de votre page de garde..."):
            try:
                # Générer le code LaTeX
                latex_code = generer_page_garde(form_data)
                
                # Générer le PDF
                pdf_bytes = generer_pdf_page_garde(form_data)
                
                # Succès
                st.success("✅ Page de garde générée avec succès !")
                
                # Afficher l'aperçu LaTeX
                afficher_apercu_latex(latex_code, form_data)
                
                # Téléchargement
                st.markdown("### 📥 Télécharger")
                
                col_dl1, col_dl2 = st.columns(2)
                
                nom_fichier = f"Page_Garde_{form_data['nom_etudiant'].replace(' ', '_')}"
                
                with col_dl1:
                    st.download_button(
                        label="📄 Télécharger en PDF",
                        data=pdf_bytes,
                        file_name=f"{nom_fichier}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                
                with col_dl2:
                    st.download_button(
                        label="📝 Télécharger le code LaTeX",
                        data=latex_code,
                        file_name=f"{nom_fichier}.tex",
                        mime="text/plain",
                        use_container_width=True
                    )
                
            except Exception as e:
                st.error(f"❌ Erreur lors de la génération : {str(e)}")
                import traceback
                with st.expander("Détails de l'erreur"):
                    st.code(traceback.format_exc())
    
    elif generer_rapport_complet_btn:
        # Génération du rapport complet
        with st.spinner("📚 Génération de votre rapport complet..."):
            try:
                # Vérifier si du contenu est fourni
                has_content = any([
                    form_data.get('remerciements'),
                    form_data.get('introduction'),
                    form_data.get('presentation_entreprise'),
                    form_data.get('description_projet'),
                    form_data.get('conclusion')
                ])
                
                if not has_content:
                    st.warning("⚠️ Vous n'avez pas fourni de contenu pour le rapport. Seule la page de garde sera générée.")
                    pdf_bytes = generer_pdf_page_garde(form_data)
                    nom_fichier = f"Page_Garde_{form_data['nom_etudiant'].replace(' ', '_')}"
                else:
                    # Générer le rapport complet
                    pdf_bytes = generer_rapport_complet(form_data)
                    nom_fichier = f"Rapport_Complet_{form_data['nom_etudiant'].replace(' ', '_')}"
                
                # Succès
                st.success("✅ Rapport généré avec succès !")
                
                # Téléchargement
                st.markdown("### 📥 Télécharger votre rapport")
                
                st.download_button(
                    label="📚 Télécharger le rapport complet",
                    data=pdf_bytes,
                    file_name=f"{nom_fichier}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
                
                # Afficher un résumé du contenu généré
                with st.expander("📋 Résumé du contenu généré"):
                    st.markdown("**Sections incluses :**")
                    sections = []
                    if form_data.get('remerciements'):
                        sections.append("Remerciements")
                    if form_data.get('introduction'):
                        sections.append("Introduction")
                    if form_data.get('presentation_entreprise'):
                        sections.append("Présentation de l'entreprise")
                    if form_data.get('description_projet'):
                        sections.append("Description du projet")
                    if form_data.get('conclusion'):
                        sections.append("Conclusion")
                    
                    if sections:
                        for section in sections:
                            st.markdown(f"✅ {section}")
                    else:
                        st.markdown("ℹ️ Seule la page de garde a été générée")
                
            except Exception as e:
                st.error(f"❌ Erreur lors de la génération : {str(e)}")
                import traceback
                with st.expander("Détails de l'erreur"):
                    st.code(traceback.format_exc())

# Si on a déjà des données générées, on les affiche
elif st.session_state.form_data:
    data = st.session_state.form_data
    st.info("📄 Vous avez déjà généré un document. Remplissez à nouveau le formulaire pour en créer un nouveau.")
    
    with st.expander("Voir les dernières données saisies"):
        # Afficher seulement les champs non vides
        filtered_data = {k: v for k, v in st.session_state.form_data.items() if v}
        st.json(filtered_data)

# Informations et guide
st.markdown("---")
st.markdown("""
### 📋 Guide d'utilisation

#### **Pour une page de garde seule :**
1. Remplissez l'onglet **📄 Page de Garde** (champs obligatoires *)
2. Cliquez sur **📄 Page de Garde**
3. Téléchargez le PDF ou le code LaTeX

#### **Pour un rapport complet :**
1. Remplissez l'onglet **📄 Page de Garde** (champs obligatoires *)
2. Remplissez l'onglet **📝 Contenu du Rapport** avec vos textes
3. Cliquez sur **📚 Rapport Complet**
4. Téléchargez le PDF complet

### 🎯 Fonctionnalités
- ✅ **Page de garde professionnelle** en noir et blanc
- ✅ **Rapport complet** avec toutes les sections académiques
- ✅ **Export PDF et LaTeX**
- ✅ **Prévisualisation** en temps réel
- ✅ **Design minimaliste** et élégant

### 📝 Exemples de contenu
**Remerciements :** "Je tiens à remercier mon encadrant et mon maître de stage..."
**Introduction :** "Ce rapport présente le travail réalisé lors de mon stage..."
**Description :** "Le projet consistait à développer une application web..."
""")

# Pied de page
st.markdown("---")
st.caption(f"© {datetime.now().year} - Générateur de Rapports Académiques")
st.caption("Développé avec Streamlit • Format académique professionnel")