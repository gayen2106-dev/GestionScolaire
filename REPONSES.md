# Réponses aux questions des TP 1 à 4

Projet : School Manager — ISEP-AT, module Développement web avec Django.

---

## TP 1 — Première application Django

**Pourquoi un environnement virtuel ? (projet A en Django X, projet B en Django Y)**
Si les deux projets partagent le même environnement Python, une seule version de Django peut y être installée. Installer la version Y pour le projet B remplace la version X, et le projet A risque de ne plus fonctionner. Un environnement virtuel isole les dépendances de chaque projet.

**Pourquoi installer Django après avoir créé le venv ?**
Pour qu'il soit installé dans l'environnement du projet et non globalement sur la machine.

**Défi d'observation**
- Qui envoie la requête ? Le navigateur (le client).
- Qui reçoit la requête ? Le serveur Django, lancé par `runserver` sur votre PC (127.0.0.1:8000).
- Quel programme répond ? Django : il trouve la route dans `urls.py`, appelle la vue, renvoie la réponse.
- Où la réponse est-elle affichée ? Dans le navigateur.

Parcours : navigateur → requête HTTP → Django → réponse HTTP → navigateur.

**Validation individuelle**
1. *Pourquoi un environnement virtuel ?* Pour isoler les bibliothèques de chaque projet, éviter les conflits de versions et pouvoir reconstruire l'environnement (`requirements.txt`).
2. *Pourquoi Django a-t-il besoin de Python ?* Django est un framework écrit en Python : nos vues, modèles et réglages sont du code Python exécuté par l'interpréteur.
3. *Projet ou application ?* Le projet est le site complet et sa configuration (`settings.py`, `urls.py`). Une application est un module qui gère un domaine précis (`students`) ; un projet en contient plusieurs.
4. *Rôle de `urls.py` ?* Associer chaque adresse à la vue qui doit répondre.
5. *Rôle de `views.py` ?* Contenir les fonctions qui reçoivent la requête et renvoient la réponse.
6. *Que se passe-t-il pour `/students/` ?* Le navigateur envoie « GET /students/ » ; Django cherche la route correspondante dans `urls.py`, appelle la vue `student_list`, qui renvoie une réponse ; le navigateur l'affiche.
7. *Pourquoi Git ?* Pour garder l'historique des modifications, revenir en arrière, travailler à plusieurs et sauvegarder le projet.

**Défi final** : les options A (`/teachers/`), C (`/about/`) et D (accueil avec liens) sont réalisées.

---

## TP 2 — Templates

**Quels problèmes voit-on dans du HTML écrit dans une chaîne Python ?**
- HTML et Python sont mélangés : code illisible, erreurs difficiles à trouver.
- Un graphiste ne peut pas modifier la page sans toucher au code Python.
- Le menu et l'en-tête sont recopiés sur chaque page : une modification = dix fichiers à changer.
- L'éditeur ne colore ni ne vérifie le HTML caché dans une chaîne.

**Que se passe-t-il avec `{{ school_nom }}` (faute de frappe) ? Est-ce dangereux ?**
Rien ne s'affiche à cet endroit, sans aucune erreur : Django remplace une variable inconnue par du vide. Ce n'est pas dangereux pour le site, mais c'est piégeux, car la faute ne se voit pas : il faut relire les noms de variables.

**Comment éviter de modifier tous les liens quand une adresse change ?**
En nommant les routes (`name=`) dans `urls.py` et en utilisant `{% url 'nom' %}` dans les templates : si l'adresse change, tous les liens suivent.

**Combien de fichiers modifier pour ajouter un lien « Enseignants » au menu ?**
Sans héritage : un fichier par page (donc 20 avec 20 pages). Avec l'héritage de templates : un seul, `base.html`.

**Validation individuelle**
1. *HttpResponse ou render() ?* `HttpResponse` renvoie un contenu écrit à la main ; `render()` remplit un template avec des données et renvoie une réponse contenant le HTML obtenu.
2. *Les trois arguments de `render()` ?* `request` (la requête reçue), le nom du template, et le contexte (le dictionnaire des données, facultatif).
3. *Pourquoi `students/templates/students/` ?* Django rassemble les templates de toutes les applications : le sous-dossier sert d'espace de noms et évite les conflits entre deux fichiers de même nom (`list.html`).
4. *`{{ ... }}` ou `{% ... %}` ?* `{{ }}` affiche une valeur ; `{% %}` exécute une logique (boucle, condition, lien, héritage).
5. *Pourquoi `{% url 'students:list' %}` plutôt que `/students/` ?* Pour ne pas écrire les adresses en dur : elles sont retrouvées automatiquement.
6. *`{% extends %}` et `{% block %}` ?* `extends` fait reprendre à la page le gabarit de base ; `block` définit les emplacements que chaque page remplit.
7. *Pourquoi pas de HTML dans la vue ?* Séparation des responsabilités : la vue prépare les données, le template s'occupe de l'affichage ; le code reste lisible, réutilisable et modifiable par un intégrateur.

---

## TP 3 — Models, base de données et ORM

**Trois problèmes d'une liste d'étudiants écrite dans `views.py`**
- Seul un développeur peut modifier les données.
- Chaque inscription oblige à modifier le code et à redémarrer le serveur.
- La recherche est difficile (boucles à écrire à la main).
- Plusieurs utilisateurs ne peuvent pas modifier les données en même temps sans conflit.
- Données et code sont mélangés : 2 000 étudiants dans `views.py`, c'est illisible.

**Que fait l'application `students` aujourd'hui (avant découpage) ?**
« Elle gère l'accueil **et** la page À propos **et** les étudiants **et** les enseignants. » Si l'on doit dire « et », l'application fait trop de choses : il faut la découper (une application = un seul sujet).

**Que se passe-t-il avec un email déjà utilisé ? Quelle ligne est responsable ?**
L'administration refuse : « Un objet Student avec ce champ email existe déjà ». C'est `unique=True` sur le champ `email` du Model.

**`get()` ou `get_object_or_404()` pour un étudiant inexistant ?**
Avec `Student.objects.get(id=999)`, on obtient une erreur 500 (le serveur « plante »). Or l'étudiant n'existe simplement pas : la bonne réponse est une 404, que `get_object_or_404` renvoie automatiquement.

**Validation individuelle**
1. *Pourquoi pas de données dans le code ?* Le code change rarement, les données tout le temps : on les sépare. La secrétaire doit pouvoir inscrire un étudiant sans développeur, et la base gère le volume, la recherche et les accès simultanés.
2. *Table, ligne, colonne, clé primaire ?* Une table regroupe les données d'un même type ; une ligne est un enregistrement (un étudiant) ; une colonne est une information (le prénom) ; la clé primaire est une colonne à valeur unique qui identifie chaque ligne (`id`, créée par Django).
3. *Qu'est-ce qu'un Model ?* Une classe Python qui décrit une table : la classe devient la table, chaque attribut devient une colonne, chaque objet devient une ligne.
4. *`makemigrations` ou `migrate` ?* `makemigrations` rédige le plan des changements (un fichier dans `migrations/`) ; `migrate` applique ce plan et crée ou modifie les tables.
5. *`all()`, `get()`, `filter()` ?* `all()` renvoie un QuerySet de tous les objets ; `get()` renvoie un seul objet (erreur s'il n'y en a aucun ou plusieurs) ; `filter()` renvoie un QuerySet des objets qui correspondent (éventuellement vide).
6. *Pourquoi `get_object_or_404` ?* Parce qu'un objet absent doit donner une 404 propre, pas une erreur 500.
7. *Pourquoi les templates n'ont-ils presque pas changé ?* Un QuerySet se parcourt comme une liste, et les attributs ont les mêmes noms que les anciennes clés du dictionnaire : seules les vues changent.
8. *Quand créer une nouvelle application ?* Quand le code traite un sujet différent : si l'on ne peut pas décrire l'application en une phrase sans le mot « et », il faut la découper.
9. *`include()` et `app_name` ?* `include()` délègue les adresses d'un préfixe au fichier `urls.py` d'une application ; `app_name` crée un espace de noms. Le lien vers la liste des étudiants s'écrit `{% url 'students:list' %}`.
10. *Pourquoi versionner les migrations mais pas `db.sqlite3` ?* Les migrations sont du code qui permet de reconstruire les mêmes tables chez chacun ; `db.sqlite3` contient les données locales de test (fichier binaire, parfois personnel), propres à chaque machine.

---

## TP 4 — Formulaires, CRUD, authentification et permissions

**Pourquoi `instance=student` est-il indispensable dans la modification ?**
Sans `instance`, le formulaire est vide et `save()` crée un **nouvel** étudiant (INSERT) : on obtiendrait un doublon, ou une erreur d'email déjà existant. Avec `instance=student`, le formulaire est pré-rempli et `save()` met à jour la ligne existante (UPDATE) : le nombre total d'étudiants reste identique.

**Validation individuelle (étape 17)**
- *`authenticate()` ou `login()` ?* `authenticate()` vérifie les identifiants et renvoie l'utilisateur (ou `None`) sans rien ouvrir ; `login()` établit la session : Django retrouvera ensuite l'utilisateur à chaque requête.
- *Authentification ou autorisation ?* L'authentification vérifie **qui** vous êtes ; l'autorisation vérifie **ce que vous avez le droit de faire** (un enseignant connecté peut modifier une fiche, mais pas la supprimer).
- *GET ou POST ?* GET sert à consulter (il ne doit rien modifier) ; POST transmet une demande de modification (création, suppression, déconnexion) et exige le jeton CSRF.
- *Masquer un bouton ou protéger une vue ?* Masquer un bouton améliore l'interface mais n'empêche personne de taper l'URL ; seuls les décorateurs `@login_required` et `@permission_required` protègent réellement côté serveur.

**Travail personnel (étape 18)** — réalisé : `TeacherForm` (`first_name`, `last_name`, `email`, `subject`), CRUD complet des enseignants, permissions `*_teacher` ajoutées aux trois groupes selon la même matrice, validation du domaine `@isepat.edu.sn`.

> Les enseignants de démonstration du TP 3 ont une adresse `@ecole.sn`. Pour **modifier** l'un d'eux, il faut saisir une adresse `@isepat.edu.sn` (règle de l'exercice).

---

## Scénarios de test (étape 15) — à compléter par vos observations

Le projet n'a pas pu être exécuté dans l'environnement qui l'a généré : lancez `python manage.py test`, puis notez dans la dernière colonne ce que vous observez dans le navigateur.

| Scénario | Résultat attendu | Test automatique | Résultat observé |
|---|---|---|---|
| Visiteur anonyme sur `/students/` | Redirection vers `/accounts/login/?next=/students/` | `test_anonymous_is_redirected_to_login` | |
| Connexion incorrecte | Message « Identifiants incorrects. » | `test_wrong_password_shows_error` | |
| Consultation : liste, détail, filtre | Pages accessibles | `test_consultation_can_read_but_not_create` | |
| Consultation : `/students/new/` | 403 | `test_consultation_can_read_but_not_create` | |
| Enseignants : créer et modifier | Autorisé | `test_teacher_can_create_and_update` | |
| Enseignants : supprimer | 403 | `test_teacher_cannot_delete` | |
| Direction : créer, modifier, supprimer | Autorisé | `test_direction_can_delete_with_post` | |
| Email dupliqué | Formulaire refusé, aucune insertion | `test_duplicate_email_is_refused` | |
| Téléphone à 3 chiffres | Erreur « Saisir 9 chiffres. » | `test_invalid_phone_is_refused` | |
| Suppression par GET | Confirmation seulement, rien supprimé | `test_direction_get_delete_only_asks_confirmation` | |
| Déconnexion par GET | 405 | `test_logout_with_get_is_refused` | |
| Recherche et filtre par classe | Fonctionnent | `test_search_and_class_filter` | |
| `/students/999/` | 404 | `test_unknown_student_gives_404` | |
