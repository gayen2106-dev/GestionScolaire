# School Manager

Application web de gestion scolaire réalisée avec Django dans le cadre des TP 1 à 4
du module *Développement web avec Django* (ISEP-AT, M. KONARE, 2026-2027).

## Description

School Manager permet de consulter, inscrire, modifier et supprimer les étudiants,
et de gérer les enseignants, depuis de vraies pages web. L'accès est protégé par une
connexion et trois niveaux de droits (Consultation, Enseignants, Direction).

Le projet est organisé en quatre applications, chacune avec un seul sujet :

| Application | Rôle |
|---|---|
| `pages` | Les pages générales du site (accueil, à propos) |
| `students` | La gestion des étudiants (CRUD, recherche, filtre par classe) |
| `teachers` | La gestion des enseignants (CRUD, domaine `@isepat.edu.sn`) |
| `accounts` | La connexion, la déconnexion et les rôles |

## Prérequis

- Python 3.10 ou plus récent
- Git
- Un éditeur de code (VS Code)

## Installation (Windows, PowerShell)

```powershell
cd school_manager

# 1. Créer l'environnement virtuel
python -m venv venv            # ou : py -m venv venv

# 2. L'activer
.\venv\Scripts\Activate.ps1    # ou, dans cmd : venv\Scripts\activate

# 3. Installer Django
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Créer la base de données (migrations déjà fournies)
python manage.py migrate

# 5. Créer les groupes, trois comptes de test et des données de démonstration
python manage.py setup_demo

# 6. Créer votre administrateur
python manage.py createsuperuser

# 7. Lancer le serveur
python manage.py runserver
```

Ouvrez ensuite <http://127.0.0.1:8000/>. Si le port 8000 est occupé :
`python manage.py runserver 8001`.

`setup_demo` affiche **une seule fois** le mot de passe de chaque compte
(`consultation`, `enseignant`, `direction`) : notez-les.
Mot de passe perdu : `python manage.py changepassword enseignant`.

## URLs disponibles

| Adresse | Contenu | Droit requis |
|---|---|---|
| `/` | Accueil et effectifs | connexion |
| `/about/` | À propos | public |
| `/accounts/login/` | Connexion | public |
| `/accounts/logout/` | Déconnexion (POST uniquement) | connexion |
| `/students/` | Liste et recherche (`?q=diop`) | `view_student` |
| `/students/<id>/` | Fiche d'un étudiant | `view_student` |
| `/students/classe/L1/` | Étudiants d'une classe | `view_student` |
| `/students/new/` | Inscrire un étudiant | `add_student` |
| `/students/<id>/edit/` | Modifier un étudiant | `change_student` |
| `/students/<id>/delete/` | Supprimer (avec confirmation) | `delete_student` |
| `/teachers/` | Liste des enseignants | `view_teacher` |
| `/teachers/new/`, `/<id>/edit/`, `/<id>/delete/` | CRUD enseignants | `add_`, `change_`, `delete_teacher` |
| `/admin/` | Administration Django | superutilisateur |

## Rôles et permissions (TP 4, étape 9)

| Groupe | Étudiants | Enseignants |
|---|---|---|
| Consultation | voir | voir |
| Enseignants | voir, ajouter, modifier | voir, ajouter, modifier |
| Direction | voir, ajouter, modifier, **supprimer** | voir, ajouter, modifier, **supprimer** |

Les groupes sont créés par `python manage.py setup_demo` (ou manuellement dans `/admin/`).
N'utilisez pas le superutilisateur pour tester les restrictions : il a tous les droits.

## Tests automatiques

```powershell
python manage.py test
```

Ils vérifient les scénarios de l'étape 15 du TP 4 (redirection des anonymes, 403,
email dupliqué, téléphone invalide, suppression par GET, déconnexion par GET → 405, etc.).

## Git

```powershell
git init
git add .
git commit -m "feat: school manager TP1 to TP4"
```

`db.sqlite3` n'est pas versionné (`.gitignore`) ; les migrations, elles, le sont.

## Structure

```
school_manager/
├── manage.py, requirements.txt, README.md, REPONSES.md, .gitignore
├── templates/            base.html, 403.html, 404.html
├── school_project/       settings.py, urls.py (include() uniquement)
├── pages/                accueil, à propos
├── students/             models, forms, views, urls, migrations, static/students/style.css
├── teachers/             models, forms, views, urls, migrations
└── accounts/             connexion, rôles, commande setup_demo
```

## Avant une mise en production

Définir `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` et `DJANGO_ALLOWED_HOSTS`, passer à
PostgreSQL, traiter les redirections `next` de façon sûre, limiter les tentatives de
connexion et configurer HTTPS.


Ndeye khady gaye APD P7
