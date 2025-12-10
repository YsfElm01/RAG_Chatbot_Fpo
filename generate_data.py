import json
import os

def generate_fpo_data():
    data = [
        {
            "question": "Quelles sont les filières en licence à la FPO ?",
            "answer": "La FPO propose des licences en Biologie, Mathématiques, Lettres, Sciences Économiques et Gestion, Droit, et Informatique. Pour plus de détails, veuillez consulter le site officiel de la FPO.",
            "keywords": ["filières", "licence", "biologie", "mathématiques", "lettres", "sciences économiques", "gestion", "droit", "informatique"],
            "category": "Filières",
            "link": "https://fpo.uiz.ac.ma/formations/licences"
        },
        {
            "question": "Comment s'inscrire à la FPO pour la rentrée 2025 ?",
            "answer": "Les inscriptions pour la rentrée 2025 sont généralement ouvertes de juillet à septembre. Le processus se fait en ligne via la plateforme officielle. Veuillez consulter le site de la FPO pour les dates exactes et les documents requis.",
            "keywords": ["inscription", "rentrée", "2025", "dates", "documents"],
            "category": "Inscriptions",
            "link": "https://fpo.uiz.ac.ma/inscriptions"
        },
        {
            "question": "Où trouver le calendrier des examens ?",
            "answer": "Le calendrier des examens est disponible sur l'espace étudiant de la FPO, ainsi que sur le tableau d'affichage de la faculté. Il est mis à jour régulièrement, veuillez le consulter fréquemment.",
            "keywords": ["calendrier", "examens", "dates"],
            "category": "Services administratifs",
            "link": "https://fpo.uiz.ac.ma/calendrier-examens"
        },
        {
            "question": "Comment obtenir un certificat de scolarité ?",
            "answer": "Pour obtenir un certificat de scolarité, vous devez en faire la demande auprès du service des affaires estudiantines de la FPO. Vous pouvez également trouver le formulaire de demande en ligne sur le site de la faculté.",
            "keywords": ["certificat", "scolarité", "demande", "service administratif"],
            "category": "Services administratifs",
            "link": "https://fpo.uiz.ac.ma/certificats"
        },
        {
            "question": "Y a-t-il des masters à la FPO ?",
            "answer": "Oui, la FPO propose plusieurs programmes de Master dans diverses spécialités. Les informations détaillées sur les masters disponibles, les conditions d'accès et les dates de candidature sont publiées sur le site web de la FPO.",
            "keywords": ["master", "programmes", "spécialités"],
            "category": "Filières",
            "link": "https://fpo.uiz.ac.ma/formations/masters"
        },
        {
            "question": "Quels sont les frais d'inscription à la FPO ?",
            "answer": "Les frais d'inscription à la FPO varient en fonction de la filière et du cycle d'études (Licence, Master). Les détails sont disponibles sur le site officiel de la FPO ou auprès du service des affaires estudiantines.",
            "keywords": ["frais", "inscription", "coût"],
            "category": "Inscriptions",
            "link": "https://fpo.uiz.ac.ma/frais-inscription"
        },
        {
            "question": "Quels sont les événements à venir à la FPO ?",
            "answer": "La FPO organise régulièrement des événements tels que des conférences, des séminaires, des journées portes ouvertes et des ateliers. Vous pouvez consulter la section 'Actualités' ou 'Événements' sur le site web de la FPO pour les dernières informations.",
            "keywords": ["événements", "conférences", "séminaires", "journées portes ouvertes", "ateliers"],
            "category": "Actualités",
            "link": "https://fpo.uiz.ac.ma/evenements"
        },
        {
            "question": "Comment contacter l'administration de la FPO ?",
            "answer": "Vous pouvez contacter l'administration de la FPO par téléphone, e-mail ou en vous rendant directement au campus. Les coordonnées complètes sont disponibles sur la page 'Contact' du site web de la FPO.",
            "keywords": ["contact", "administration", "téléphone", "e-mail", "adresse"],
            "category": "Contact",
            "link": "https://fpo.uiz.ac.ma/contact"
        },
        {
            "question": "Quels sont les horaires d'ouverture de la bibliothèque de la FPO ?",
            "answer": "Les horaires d'ouverture de la bibliothèque de la FPO sont affichés à l'entrée de la bibliothèque et sur le site web de la faculté. Ils peuvent varier pendant les périodes d'examens.",
            "keywords": ["bibliothèque", "horaires", "ouverture"],
            "category": "Services",
            "link": "https://fpo.uiz.ac.ma/bibliotheque"
        },
        {
            "question": "Comment accéder à l'espace étudiant en ligne ?",
            "answer": "L'espace étudiant est accessible via le site web de la FPO en utilisant vos identifiants universitaires. Si vous rencontrez des difficultés, contactez le support technique de la faculté.",
            "keywords": ["espace étudiant", "accès", "connexion", "identifiants"],
            "category": "Services",
            "link": "https://fpo.uiz.ac.ma/espace-etudiant"
        }
    ]

    output_dir = os.path.join(os.path.dirname(__file__), 'app', 'data')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'knowledge_base.json')

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Données générées et sauvegardées dans {output_path}")

if __name__ == "__main__":
    generate_fpo_data()


