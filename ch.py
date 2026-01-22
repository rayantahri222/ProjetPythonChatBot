import streamlit as st
from datetime import datetime
from openai import OpenAI
import os

# Configuration Streamlit
st.set_page_config(page_title="ChatBot Étudiant", layout="centered", initial_sidebar_state="collapsed")
st.title("🎓 ChatBot Étudiant")


client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)


emplois = {
    "lundi": ["Unix/Linux 9:00 - 12:30", "Java 14:00 - 17:30"],
    "mardi": ["Anglais 14:00 - 15:30"],
    "mercredi": ["Français 14:00 - 15:30", "Espagnol 16:00 - 17:30"],
    "jeudi": ["Programmation .NET 9:00 - 12:30", "Python 14:00 - 17:30"],
    "vendredi": ["Reseau 9:00 - 12:30"]
}

notes = {
    "ahmad": ["Unix/Linux : 13", "Java : 15", "Anglais : 19", "Français : 20", "Espagnol : 12", "Programation.NET : 13", "Python : 13", "Reseau : 16"],
    "sami": ["Unix/Linux : 16", "Java : 14.30", "Anglais : 20", "Français : 14.25", "Espagnol : 11", "Programation.NET : 13", "Python : 13", "Reseau : 16"],
    "rania": ["Unix/Linux : 20", "Java : 10", "Anglais : 18", "Français : 17", "Espagnol : 13", "Programation.NET : 13", "Python : 15", "Reseau : 16"],
    "zakaria": ["Unix/Linux : 11", "Java : 13", "Anglais : 16.50", "Français : 20", "Espagnol : 15", "Programation.NET : 17", "Python : 13", "Reseau : 18"],
    "amira": ["Unix/Linux : 15.50", "Java : 16", "Anglais : 17", "Français : 18", "Espagnol : 12", "Programation.NET : 17", "Python : 16", "Reseau : 18"],
    "zineb": ["Unix/Linux : 11.75", "Java : 12", "Anglais : 20", "Français : 20", "Espagnol : 20", "Programation.NET : 17", "Python : 17", "Reseau : 18"],
    "saad": ["Unix/Linux : 20", "Java : 12", "Anglais : 15", "Français : 19", "Espagnol : 18", "Programation.NET : 13", "Python : 11", "Reseau : 14"],
    "adam": ["Unix/Linux : 18", "Java : 14", "Anglais : 20", "Français : 20", "Espagnol : 16", "Programation.NET : 13", "Python : 12", "Reseau : 14"],
    "abdelah": ["Unix/Linux : 10", "Java : 19", "Anglais : 18", "Français : 19", "Espagnol : 15.30", "Programation.NET : 13", "Python : 10", "Reseau : 19"],
    "samia": ["Unix/Linux : 14.75", "Java : 18", "Anglais : 16", "Français : 16.30", "Espagnol : 10", "Programation.NET : 16", "Python : 20", "Reseau : 19"],
    "fatima": ["Unix/Linux : 12.80", "Java : 11", "Anglais : 15.30", "Français : 18", "Espagnol : 13", "Programation.NET : 16", "Python : 19", "Reseau : 20"],
    "yasser": ["Unix/Linux : 9.50", "Java : 16.50", "Anglais : 20", "Français : 20", "Espagnol : 18", "Programation.NET : 16", "Python : 17", "Reseau : 20"],
    "reda": ["Unix/Linux : 15.30", "Java : 15.75", "Anglais : 14", "Français : 19", "Espagnol : 14.30", "Programation.NET : 16", "Python : 16", "Reseau : 20"]
}

examen1 = {
    "semestre1": ["6 semaines: enseignements", "1 semaine: Controle continue N1", "6 semaines: enseignements", "1 semaine: controle continue N2", "1 semaine: preparation", "1 semaine: EFM"],
}

examen2 = {
    "semestre2": ["6 semaines: enseignements", "1 semaine: Controle continue N1", "6 semaines: enseignements", "1 semaine: controle continue N2", "1 semaine: preparation", "1 semaine: EFM", "stage: selon chaque niveau"],
}

def ask_openrouter(user_message):
    """Envoie une question à OpenRouter et retourne la réponse"""
    try:
        response = client.chat.completions.create(
            model="deepseek/deepseek-chat",  # Modèle spécifique pour OpenRouter
            messages=[
                {"role": "system", "content": "Tu es un assistant étudiant utile. Réponds en français et de manière concise. Réponds brièvement et directement."},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7
            
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Erreur API: {str(e)}")
        return "Désolé, je ne peux pas répondre pour le moment. Essayez une autre question."

def get_response(user_input):
    """Traite l'entrée utilisateur et retourne la réponse"""
    user_input_lower = user_input.lower().strip()
    
    if user_input_lower in ["", " "]:
        return "Que puis-je faire pour vous ?"
    
    if "bonjour" in user_input_lower or "salut" in user_input_lower or "hello" in user_input_lower:
        return "Salut ! 👋 Comment puis-je t'aider aujourd'hui ?"
    
    elif "date" in user_input_lower:
        date = datetime.now().strftime("%d/%m/%Y")
        return f"📅 La date d'aujourd'hui est : **{date}**"
    
    elif "heure" in user_input_lower or "heur" in user_input_lower:
        temps = datetime.now().strftime("%H:%M")
        return f"🕐 Il est actuellement : **{temps}**"
    
    elif "cours" in user_input_lower or "emploi" in user_input_lower or "horaire" in user_input_lower:
        if any(jour in user_input_lower for jour in emplois.keys()):
            for jour in emplois.keys():
                if jour in user_input_lower:
                    cours_list = "\n".join([f"• {c}" for c in emplois[jour]])
                    return f"**📚 Les cours du {jour.capitalize()} :**\n{cours_list}"
        return "Pour quel jour voulez-vous les cours ? (lundi, mardi, mercredi, jeudi, vendredi)"
    
    elif any(jour in user_input_lower for jour in emplois.keys()):
        for jour in emplois.keys():
            if jour in user_input_lower:
                cours_list = "\n".join([f"• {c}" for c in emplois[jour]])
                return f"**📚 Les cours du {jour.capitalize()} :**\n{cours_list}"
    
    elif "note" in user_input_lower or "notes" in user_input_lower or "note?" in user_input_lower:
        return "Quel est votre nom ? (ex: ahmad, sami, rania, etc.)"
    
    elif user_input_lower in notes:
        notes_list = "\n".join([f"• {n}" for n in notes[user_input_lower]])
        return f"**📊 Notes de {user_input_lower.capitalize()} :**\n{notes_list}"
    
    elif "controle" in user_input_lower or "controles" in user_input_lower or "examen" in user_input_lower or "examens" in user_input_lower:
        return "Pour quel semestre ? (semestre1 ou semestre2)"
    
    elif user_input_lower in ["semestre1", "semestre 1"]:
        exam_list = "\n".join([f"• {e}" for e in examen1["semestre1"]])
        return f"**📅 Calendrier Semestre 1 :**\n{exam_list}"
    
    elif user_input_lower in ["semestre2", "semestre 2"]:
        exam_list = "\n".join([f"• {e}" for e in examen2["semestre2"]])
        return f"**📅 Calendrier Semestre 2 :**\n{exam_list}"
    
    elif "aide" in user_input_lower or "help" in user_input_lower:
        return "Je peux vous aider avec :\n• La date et l'heure\n• Les horaires des cours\n• Les notes des étudiants\n• Le calendrier des examens\n• Répondre à vos questions générales"
    
    else:
        # Utiliser OpenRouter pour les autres questions
        response = ask_openrouter(user_input)
        return f"🤖 {response}"

# Initialiser l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Afficher les messages précédents
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Zone d'entrée utilisateur
user_input = st.chat_input("Posez votre question ici...")

if user_input:
    # Ajouter le message utilisateur
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Générer la réponse
    with st.spinner("Je réfléchis..."):
        response = get_response(user_input)
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

# Sidebar avec informations
with st.sidebar:
    st.markdown("### 📋 Mots-clés disponibles")
    st.markdown("""
    **Informations pratiques:**
    - **date** : Date du jour
    - **heure** : Heure actuelle
    - **cours [jour]** : Horaires des cours
    - **notes** : Consulter les notes
    
    **Calendrier:**
    - **controle** : Calendrier des examens
    - **semestre1** : Détails semestre 1
    - **semestre2** : Détails semestre 2
    
    **Autre:**
    - **aide** : Voir cette aide
    - Autres questions : IA générale
    """)
    
    st.markdown("---")
    st.markdown("### 👥 Liste des étudiants")
    students = list(notes.keys())
    cols = st.columns(2)
    for i, student in enumerate(students):
        with cols[i % 2]:
            st.text(f"• {student.capitalize()}")
    
    st.markdown("---")
    st.info("ℹ️ Projet ChatBot Étudiant - Pour usage éducatif")


st.caption("💡 Exemples : 'Quels cours le lundi ?', 'Notes de ahmad', 'Quelle est la date ?'")
