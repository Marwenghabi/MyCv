"""Génère les CV PDF (français et anglais) au format A4 européen.

Usage :  python tools/build_cv.py
Produit cv/CV-Marwen-Ghabi-FR.pdf et cv/CV-Marwen-Ghabi-EN.pdf en imprimant
une page HTML avec Google Chrome (ou Edge) en mode headless.
Le contenu suit celui du site (index.html et js/translations.js) : pensez à
mettre les deux à jour ensemble.
"""

import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHOTO = (ROOT / "img" / "Marwen-Ghabi.jpg").as_uri()

# Chrome d'abord : en mode headless, Edge peut se fermer sans écrire le PDF.
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "google-chrome",
    "chromium",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "msedge",
]

CONTACT = {
    "email": "marouenghabi.ghabi@gmail.com",
    "phone": "+216 99 354 421",
    "linkedin": "linkedin.com/in/marwen-ghabi",
    "github": "github.com/Marwenghabi",
}

CONTENT = {
    "fr": {
        "lang": "fr",
        "title": "Ingénieur développement logiciel & DevOps",
        "location": "Tunis, Tunisie",
        "mobility": "Ouvert à une relocalisation en Europe et au télétravail",
        "h_profile": "Profil",
        "profile": (
            "Ingénieur logiciel Java/Spring Boot et DevOps, avec plus de cinq ans d'expérience sur des applications "
            "métier. Je conçois des architectures microservices, des traitements "
            "par lots et des échanges asynchrones (Kafka, RabbitMQ), j'intègre des solutions de paiement en ligne et "
            "j'automatise les déploiements avec des pipelines CI/CD, Docker et Kubernetes. Rigoureux, méthodique et "
            "orienté résultats, à l'aise en équipe agile. Ouvert à des opportunités en Europe (France, Allemagne, "
            "Italie, Belgique…), en relocalisation ou en télétravail."
        ),
        "h_exp": "Expérience professionnelle",
        "jobs": [
            {
                "title": "Ingénieur développement logiciel & DevOps",
                "company": "Discovery Intech",
                "place": "Tunis, Tunisie",
                "date": "05/2024 – aujourd'hui",
                "items": [
                    "Applications web internes pour des systèmes ERP (Spring Boot, Angular, Bootstrap, PrimeNG) intégrant les données du SI QAD.",
                    "Traitements par lots avec Spring Batch (jobs planifiés) et traitements multithreads pour intégrer de gros volumes de données.",
                    "Échanges asynchrones entre services avec Apache Kafka ; exposition et consommation de services REST et SOAP.",
                    "Sécurisation des applications et des API avec Spring Security (authentification, rôles).",
                    "Pipelines CI/CD (Git, Jenkins, Nexus) et déploiement d'applications conteneurisées avec Docker et Kubernetes.",
                ],
                "tech": "Java, Spring Boot, Spring Batch, Spring Security, Kafka, REST, SOAP, Hibernate, PostgreSQL, Angular, PrimeNG, Bootstrap, Jenkins, Nexus, Docker, Kubernetes, Scrum",
            },
            {
                "title": "Développeur Full Stack",
                "company": "Dopify Software & Technologies",
                "place": "Tunisie",
                "date": "05/2022 – 05/2024",
                "items": [
                    "Intégration des passerelles de paiement en ligne ClickToPay et RunPay (paiement électronique en Tunisie) dans une architecture microservices.",
                    "Développement de microservices Java 11 / Spring Boot communiquant de façon asynchrone via RabbitMQ.",
                    "Développement de logiciels internes et renforcement de la sécurité des sites web et des applications.",
                    "Participation au développement et à l'optimisation d'une plateforme de podcasting ; pipelines CI/CD.",
                ],
                "tech": "Java 11, Spring Boot, microservices, RabbitMQ, Hibernate, Maven, REST, ReactJS, Azure DevOps, Jenkins, SonarQube, GitLab",
            },
            {
                "title": "Développeur Full Stack",
                "company": "IGA Tunisia",
                "place": "Tunis, Tunisie",
                "date": "05/2021 – 05/2022",
                "items": [
                    "Logiciels internes pour des compagnies d'assurance ; migration des services web SOAP.",
                    "Intégration de Google Maps pour la gestion centralisée des adresses des utilisateurs du portail.",
                    "Bibliothèques propres au projet et optimisation avancée des requêtes SQL ; nouveaux modules de gestion documentaire et de cotisations.",
                ],
                "tech": "Java, J2EE, Spring, ReactJS, SOA, Azure DevOps, SVN, Git, Scrum",
            },
        ],
        "h_intern": "Stages",
        "internships": [
            ("02/2020 – 07/2020", "Stage de fin d'études – Profindis", "Application web de gestion des contrats (React.js, Node.js, MongoDB, Blockchain)."),
            ("03/2019 – 02/2020", "Chercheur stagiaire – Laboratoire LATIS", "Plateforme IoT/LoRaWAN sur réseau 5G (Raspberry Pi, Docker)."),
            ("2017 · 2019", "Stagiaire développeur – Media Web Services", "Applications web et Android (Java, J2EE, JSF, Hibernate, Firebase)."),
        ],
        "h_projects": "Projets personnels",
        "projects": [
            ("Application de covoiturage", "Android, Java, Firebase"),
            ("Chatbot de recommandation vestimentaire", "C#, HTML5"),
            ("Application de gestion éducative", "PHP, MySQL"),
            ("Robot mobile télécommandé", "Arduino, Bluetooth, Android"),
        ],
        "h_edu": "Formation",
        "education": [
            ("2017 – 2020", "Diplôme national d'ingénieur en informatique", "ISSATSo – Sousse, Tunisie", "Niveau Master (Bac+5) – niveau 7 du CEC/EQF"),
            ("2017 – 2020", "Mastère de recherche en systèmes d'information et intelligence", "ISIGK – Kairouan, Tunisie", ""),
            ("2014 – 2017", "Licence en informatique", "ISIGK – Kairouan, Tunisie", ""),
        ],
        "h_certs": "Certifications",
        "certs": ["Certification Java (2019)", "RHCSA – Red Hat Certified System Administrator (janvier 2023)"],
        "h_skills": "Compétences",
        "skills": [
            ("Back-end", "Java 11+, Spring Boot, Spring Batch, Spring Security, J2EE, Hibernate, multithreading, REST, SOAP, Node.js, Python"),
            ("Front-end", "Angular, PrimeNG, Bootstrap, ReactJS, TypeScript, JavaScript, HTML5/CSS3"),
            ("Données & messagerie", "PostgreSQL, MySQL, MongoDB, SQL/NoSQL, Apache Kafka, RabbitMQ"),
            ("DevOps", "Docker, Kubernetes, Jenkins, Nexus, GitLab CI/CD, Azure DevOps, SonarQube, Linux, Git, SVN"),
            ("Méthodes", "Scrum, CI/CD, microservices, revue de code"),
        ],
        "h_lang": "Langues (CECR)",
        "languages": [("Arabe", "Langue maternelle"), ("Français", "B2 – Intermédiaire avancé"), ("Anglais", "B2 – Intermédiaire avancé")],
        "h_interests": "Centres d'intérêt",
        "interests": "Sport (football), lecture, voyages, veille technologique",
        "out": "CV-Marwen-Ghabi-FR.pdf",
    },
    "en": {
        "lang": "en",
        "title": "Software & DevOps Engineer",
        "location": "Tunis, Tunisia",
        "mobility": "Open to relocation within Europe and to remote work",
        "h_profile": "Profile",
        "profile": (
            "Software engineer specializing in Java/Spring Boot development and DevOps, with over five years of "
            "experience building business applications. I design microservice architectures, batch processing and "
            "asynchronous messaging (Kafka, RabbitMQ), integrate online payment solutions, and automate deployments "
            "with CI/CD pipelines, Docker and Kubernetes. Rigorous, methodical and results-driven, I enjoy working in "
            "agile teams. Open to opportunities across Europe (France, Germany, Italy, Belgium and beyond), either "
            "through relocation or remote work."
        ),
        "h_exp": "Professional experience",
        "jobs": [
            {
                "title": "Software & DevOps Engineer",
                "company": "Discovery Intech",
                "place": "Tunis, Tunisia",
                "date": "05/2024 – present",
                "items": [
                    "Develop internal web applications for ERP systems (Spring Boot, Angular, Bootstrap, PrimeNG) and integrate data from the QAD information system.",
                    "Design batch processing with Spring Batch (scheduled jobs) and multithreaded processing to integrate large volumes of data.",
                    "Implement asynchronous messaging between services with Apache Kafka; expose and consume REST and SOAP services.",
                    "Secure applications and APIs with Spring Security (authentication, role-based access).",
                    "Build CI/CD pipelines (Git, Jenkins, Nexus) and deploy containerized applications with Docker and Kubernetes.",
                ],
                "tech": "Java, Spring Boot, Spring Batch, Spring Security, Kafka, REST, SOAP, Hibernate, PostgreSQL, Angular, PrimeNG, Bootstrap, Jenkins, Nexus, Docker, Kubernetes, Scrum",
            },
            {
                "title": "Full Stack Developer",
                "company": "Dopify Software & Technologies",
                "place": "Tunisia",
                "date": "05/2022 – 05/2024",
                "items": [
                    "Integrated the ClickToPay and RunPay online payment gateways (Tunisian e-payment) into a microservices architecture.",
                    "Developed Java 11 / Spring Boot microservices that communicate asynchronously through RabbitMQ.",
                    "Developed internal software and strengthened the security of websites and applications.",
                    "Contributed to the development and optimization of a podcasting platform; maintained CI/CD pipelines.",
                ],
                "tech": "Java 11, Spring Boot, microservices, RabbitMQ, Hibernate, Maven, REST, ReactJS, Azure DevOps, Jenkins, SonarQube, GitLab",
            },
            {
                "title": "Full Stack Developer",
                "company": "IGA Tunisia",
                "place": "Tunis, Tunisia",
                "date": "05/2021 – 05/2022",
                "items": [
                    "Developed internal software for insurance companies; migrated SOAP web services.",
                    "Integrated Google Maps to centralize the management of portal users' addresses.",
                    "Built project-specific libraries and optimized SQL queries; added document management and contributions modules.",
                ],
                "tech": "Java, J2EE, Spring, ReactJS, SOA, Azure DevOps, SVN, Git, Scrum",
            },
        ],
        "h_intern": "Internships",
        "internships": [
            ("02/2020 – 07/2020", "Final-year intern – Profindis", "Contract management web application (React.js, Node.js, MongoDB, Blockchain)."),
            ("03/2019 – 02/2020", "Research intern – LATIS Laboratory", "IoT/LoRaWAN platform on a 5G network (Raspberry Pi, Docker)."),
            ("2017 · 2019", "Developer intern – Media Web Services", "Web and Android applications (Java, J2EE, JSF, Hibernate, Firebase)."),
        ],
        "h_projects": "Personal projects",
        "projects": [
            ("Carpooling mobile app", "Android, Java, Firebase"),
            ("Outfit recommendation chatbot", "C#, HTML5"),
            ("School management application", "PHP, MySQL"),
            ("Remote-controlled mobile robot", "Arduino, Bluetooth, Android"),
        ],
        "h_edu": "Education",
        "education": [
            ("2017 – 2020", "National Engineering Degree in Computer Science", "ISSATSo – Sousse, Tunisia", "Master's-level degree – EQF level 7"),
            ("2017 – 2020", "Research Master's in Information Systems and Intelligence", "ISIGK – Kairouan, Tunisia", ""),
            ("2014 – 2017", "Bachelor's Degree in Computer Science", "ISIGK – Kairouan, Tunisia", ""),
        ],
        "h_certs": "Certifications",
        "certs": ["Java Certification (2019)", "RHCSA – Red Hat Certified System Administrator (January 2023)"],
        "h_skills": "Skills",
        "skills": [
            ("Back end", "Java 11+, Spring Boot, Spring Batch, Spring Security, J2EE, Hibernate, multithreading, REST, SOAP, Node.js, Python"),
            ("Front end", "Angular, PrimeNG, Bootstrap, ReactJS, TypeScript, JavaScript, HTML5/CSS3"),
            ("Data & messaging", "PostgreSQL, MySQL, MongoDB, SQL/NoSQL, Apache Kafka, RabbitMQ"),
            ("DevOps", "Docker, Kubernetes, Jenkins, Nexus, GitLab CI/CD, Azure DevOps, SonarQube, Linux, Git, SVN"),
            ("Methods", "Scrum, CI/CD, microservices, code reviews"),
        ],
        "h_lang": "Languages (CEFR)",
        "languages": [("Arabic", "Native"), ("French", "B2 – Upper intermediate"), ("English", "B2 – Upper intermediate")],
        "h_interests": "Interests",
        "interests": "Sports (football), reading, travel, keeping up with tech",
        "out": "CV-Marwen-Ghabi-EN.pdf",
    },
}

CSS = """
@page { size: A4; margin: 12mm 13mm 12mm 13mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Segoe UI", Roboto, Arial, sans-serif; font-size: 10pt; line-height: 1.4; color: #2b2f33; }
.accent { color: #bd5d38; }
header { display: flex; gap: 14px; align-items: center; padding-bottom: 8px; border-bottom: 2.5px solid #bd5d38; }
header img { width: 84px; height: 84px; border-radius: 50%; object-fit: cover; border: 3px solid #f3ddd3; }
h1 { margin: 0; font-size: 22pt; letter-spacing: 0.5px; line-height: 1.1; }
.role { margin: 2px 0 6px; font-size: 11.5pt; font-weight: 700; color: #bd5d38; text-transform: uppercase; letter-spacing: 0.4px; }
.contact { display: flex; flex-wrap: wrap; gap: 2px 14px; font-size: 9.5pt; color: #495057; }
.mobility { margin-top: 4px; display: inline-block; padding: 1px 8px; border-radius: 10px; background: #f6e7e0; color: #9a4a2b; font-weight: 600; font-size: 9.5pt; }
.cols { display: grid; grid-template-columns: 1fr 34%; gap: 16px; margin-top: 10px; }
h2 { margin: 11px 0 5px; padding-bottom: 2px; font-size: 11.5pt; text-transform: uppercase; letter-spacing: 0.6px; color: #bd5d38; border-bottom: 1px solid #ecd2c6; }
h2:first-child { margin-top: 0; }
.profile { margin: 0; text-align: justify; }
.job { margin-bottom: 8px; break-inside: avoid; }
.job-head { display: flex; justify-content: space-between; gap: 8px; }
.job-title { font-weight: 700; font-size: 11pt; }
.date { color: #868e96; font-size: 9.5pt; white-space: nowrap; }
.company { color: #bd5d38; font-weight: 600; font-size: 10pt; }
ul { margin: 2px 0 2px; padding-left: 14px; }
li { margin-bottom: 1px; }
.tech { font-size: 9.5pt; color: #6c757d; }
.tech b { color: #495057; }
.small-item { margin-bottom: 4px; break-inside: avoid; }
.small-item b { font-size: 10pt; }
.side-block { margin-bottom: 6px; break-inside: avoid; }
.side-label { font-weight: 700; font-size: 10pt; }
.side-text { font-size: 9.5pt; color: #495057; }
.equiv { font-size: 9.5pt; color: #9a4a2b; font-weight: 600; }
.keep { break-inside: avoid; }
h2 { break-after: avoid; }
.lang-row { display: flex; justify-content: space-between; gap: 6px; font-size: 9.5pt; }
"""


def esc(text):
    return html.escape(text, quote=True)


def render(c):
    jobs = "".join(
        f"""<div class="job"><div class="job-head"><span class="job-title">{esc(j['title'])}</span>
        <span class="date">{esc(j['date'])}</span></div>
        <div class="company">{esc(j['company'])} · {esc(j['place'])}</div>
        <ul>{''.join(f'<li>{esc(i)}</li>' for i in j['items'])}</ul>
        <div class="tech"><b>Tech :</b> {esc(j['tech'])}</div></div>"""
        if c["lang"] == "fr"
        else f"""<div class="job"><div class="job-head"><span class="job-title">{esc(j['title'])}</span>
        <span class="date">{esc(j['date'])}</span></div>
        <div class="company">{esc(j['company'])} · {esc(j['place'])}</div>
        <ul>{''.join(f'<li>{esc(i)}</li>' for i in j['items'])}</ul>
        <div class="tech"><b>Tech:</b> {esc(j['tech'])}</div></div>"""
        for j in c["jobs"]
    )
    internships = "".join(
        f'<div class="small-item"><b>{esc(t)}</b> <span class="date">· {esc(d)}</span><br>'
        f'<span class="side-text">{esc(x)}</span></div>'
        for d, t, x in c["internships"]
    )
    projects = "".join(
        f'<div class="small-item"><b>{esc(t)}</b> <span class="tech">– {esc(x)}</span></div>' for t, x in c["projects"]
    )
    education = "".join(
        f'<div class="side-block"><div class="side-label">{esc(t)}</div>'
        f'<div class="side-text">{esc(s)} · {esc(d)}</div>'
        + (f'<div class="equiv">{esc(e)}</div>' if e else "")
        + "</div>"
        for d, t, s, e in c["education"]
    )
    certs = "".join(f'<div class="side-text">• {esc(x)}</div>' for x in c["certs"])
    skills = "".join(
        f'<div class="side-block"><div class="side-label">{esc(t)}</div><div class="side-text">{esc(x)}</div></div>'
        for t, x in c["skills"]
    )
    languages = "".join(
        f'<div class="lang-row"><b>{esc(n)}</b><span>{esc(l)}</span></div>' for n, l in c["languages"]
    )
    return f"""<!DOCTYPE html><html lang="{c['lang']}"><head><meta charset="utf-8">
<title>Marwen Ghabi – CV</title><style>{CSS}</style></head><body>
<header><img src="{PHOTO}" alt="">
<div><h1>Marwen <span class="accent">Ghabi</span></h1>
<div class="role">{esc(c['title'])}</div>
<div class="contact"><span>{esc(c['location'])}</span><span>{CONTACT['email']}</span><span>{CONTACT['phone']}</span>
<span>{CONTACT['linkedin']}</span><span>{CONTACT['github']}</span></div>
<div class="mobility">{esc(c['mobility'])}</div></div></header>
<div class="cols"><main>
<h2>{esc(c['h_profile'])}</h2><p class="profile">{esc(c['profile'])}</p>
<h2>{esc(c['h_exp'])}</h2>{jobs}
<h2>{esc(c['h_intern'])}</h2>{internships}
<section class="keep"><h2>{esc(c['h_projects'])}</h2>{projects}</section>
</main><aside>
<h2>{esc(c['h_skills'])}</h2>{skills}
<h2>{esc(c['h_edu'])}</h2>{education}
<h2>{esc(c['h_certs'])}</h2>{certs}
<h2>{esc(c['h_lang'])}</h2>{languages}
<h2>{esc(c['h_interests'])}</h2><div class="side-text">{esc(c['interests'])}</div>
</aside></div></body></html>"""


def find_browser():
    for candidate in BROWSERS:
        if os.path.isfile(candidate):
            return candidate
        found = shutil.which(candidate)
        if found:
            return found
    sys.exit("Chrome ou Edge introuvable : installez l'un des deux pour générer les PDF.")


def main():
    browser = find_browser()
    out_dir = ROOT / "cv"
    out_dir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for c in CONTENT.values():
            page = Path(tmp) / f"cv-{c['lang']}.html"
            output = render(c)
            if c["lang"] == "fr":
                # typographie française : espace insécable avant « ; » et « : »
                output = output.replace(" ;", " ;").replace(" :", " :")
            page.write_text(output, encoding="utf-8")
            target = out_dir / c["out"]
            before = target.stat().st_mtime if target.exists() else None
            subprocess.run(
                [
                    browser,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-pdf-header-footer",
                    f"--user-data-dir={Path(tmp) / 'profile'}",
                    f"--print-to-pdf={target}",
                    page.as_uri(),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=120,
            )
            if not target.exists() or target.stat().st_mtime == before:
                sys.exit(f"Le navigateur n'a pas écrit {target.name} ({browser}).")
            print("OK", target.relative_to(ROOT), target.stat().st_size, "octets")


if __name__ == "__main__":
    main()
