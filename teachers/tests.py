from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from accounts.roles import create_roles

from .models import Teacher

User = get_user_model()
PASSWORD = "mot-de-passe-de-test-123"


class TeacherTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        create_roles()
        for username, group in [
            ("consultation", "Consultation"),
            ("enseignant", "Enseignants"),
            ("direction", "Direction"),
        ]:
            user = User.objects.create_user(username, password=PASSWORD)
            user.groups.add(Group.objects.get(name=group))
        cls.ba = Teacher.objects.create(
            first_name="Mamadou", last_name="Ba",
            email="mamadou.ba@isepat.edu.sn", subject="Mathématiques",
        )

    def login(self, username):
        self.assertTrue(self.client.login(username=username, password=PASSWORD))

    def data(self, **changes):
        base = {
            "first_name": "Aïssatou", "last_name": "Sy",
            "email": "aissatou.sy@isepat.edu.sn", "subject": "Informatique",
        }
        base.update(changes)
        return base

    def test_anonymous_is_redirected(self):
        response = self.client.get(reverse("teachers:list"))
        self.assertEqual(response.status_code, 302)

    def test_consultation_reads_only(self):
        self.login("consultation")
        self.assertEqual(self.client.get(reverse("teachers:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("teachers:create")).status_code, 403)

    def test_teacher_group_creates_and_updates(self):
        self.login("enseignant")
        self.client.post(reverse("teachers:create"), self.data())
        sy = Teacher.objects.get(last_name="Sy")
        self.client.post(
            reverse("teachers:update", args=[sy.id]), self.data(subject="Anglais")
        )
        sy.refresh_from_db()
        self.assertEqual(sy.subject, "Anglais")

    def test_domain_is_validated(self):
        self.login("enseignant")
        response = self.client.post(
            reverse("teachers:create"), self.data(email="aissatou@gmail.com")
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Teacher.objects.filter(last_name="Sy").exists())

    def test_only_direction_deletes(self):
        url = reverse("teachers:delete", args=[self.ba.id])
        self.login("enseignant")
        self.assertEqual(self.client.post(url).status_code, 403)
        self.client.logout()
        self.login("direction")
        self.client.post(url)
        self.assertFalse(Teacher.objects.filter(id=self.ba.id).exists())
