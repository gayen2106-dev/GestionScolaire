import secrets

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand

from accounts.roles import create_roles
from students.models import Student
from teachers.models import Teacher

DEMO_USERS = [
    ("consultation", "Consultation"),
    ("enseignant", "Enseignants"),
    ("direction", "Direction"),
]

DEMO_STUDENTS = [
    ("Awa", "Diop", "awa.diop@ecole.sn", "L1", True, "771234567"),
    ("Moussa", "Fall", "moussa.fall@ecole.sn", "L2", True, ""),
    ("Fatou", "Ndiaye", "fatou.ndiaye@ecole.sn", "L1", False, ""),
    ("Ibrahima", "Sow", "ibrahima.sow@ecole.sn", "L3", True, ""),
    ("Mariama", "Ba", "mariama.ba@ecole.sn", "L2", True, ""),
    ("Ousmane", "Cissé", "ousmane.cisse@ecole.sn", "L3", True, ""),
]

DEMO_TEACHERS = [
    ("Mamadou", "Ba", "mamadou.ba@ecole.sn", "Mathématiques"),
    ("Aïssatou", "Sy", "aissatou.sy@ecole.sn", "Informatique"),
    ("Cheikh", "Diallo", "cheikh.diallo@ecole.sn", "Anglais"),
]


class Command(BaseCommand):
    help = "Crée les groupes, trois comptes de démonstration et des données de test."

    def handle(self, *args, **options):
        create_roles()
        self.stdout.write("Groupes créés : Consultation, Enseignants, Direction.")

        User = get_user_model()
        self.stdout.write("Comptes :")
        for username, group_name in DEMO_USERS:
            user, created = User.objects.get_or_create(username=username)
            if created:
                password = secrets.token_urlsafe(10)
                user.set_password(password)
                user.save()
                self.stdout.write(f"  {username:<13} mot de passe : {password}")
            else:
                self.stdout.write(f"  {username:<13} existe déjà (mot de passe inchangé)")
            user.groups.set([Group.objects.get(name=group_name)])

        for first, last, email, classe, active, phone in DEMO_STUDENTS:
            Student.objects.get_or_create(
                email=email,
                defaults={
                    "first_name": first, "last_name": last,
                    "classe": classe, "active": active, "phone": phone,
                },
            )
        for first, last, email, subject in DEMO_TEACHERS:
            Teacher.objects.get_or_create(
                email=email,
                defaults={"first_name": first, "last_name": last, "subject": subject},
            )
        self.stdout.write(self.style.SUCCESS(
            f"{Student.objects.count()} étudiants et {Teacher.objects.count()} enseignants en base."
        ))
        self.stdout.write(
            "Notez ces mots de passe maintenant : ils ne sont affichés qu'une fois. "
            "Mot de passe perdu : python manage.py changepassword <compte>"
        )
