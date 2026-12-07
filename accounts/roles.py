"""Groupes et permissions de School Manager (matrice du TP 4, étape 9)."""
from django.contrib.auth.models import Group, Permission

VIEW = ["students.view_student", "teachers.view_teacher"]
EDIT = [
    "students.add_student", "students.change_student",
    "teachers.add_teacher", "teachers.change_teacher",
]
DELETE = ["students.delete_student", "teachers.delete_teacher"]

ROLES = {
    "Consultation": VIEW,
    "Enseignants": VIEW + EDIT,
    "Direction": VIEW + EDIT + DELETE,
}


def create_roles():
    """Crée (ou met à jour) les trois groupes avec leurs permissions."""
    for group_name, codes in ROLES.items():
        group, _ = Group.objects.get_or_create(name=group_name)
        permissions = []
        for code in codes:
            app_label, codename = code.split(".")
            permissions.append(
                Permission.objects.get(
                    content_type__app_label=app_label, codename=codename
                )
            )
        group.permissions.set(permissions)
