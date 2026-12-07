from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from accounts.roles import create_roles

from .models import Student

User = get_user_model()
PASSWORD = "mot-de-passe-de-test-123"

VALID_DATA = {
    "first_name": "Khady",
    "last_name": "Gueye",
    "email": "khady.gueye@ecole.sn",
    "classe": "L1",
    "phone": "",
    "birth_date": "",
    "active": "on",
}


class StudentTests(TestCase):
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
        cls.awa = Student.objects.create(
            first_name="Awa", last_name="Diop",
            email="awa.diop@ecole.sn", classe="L1",
        )
        Student.objects.create(
            first_name="Moussa", last_name="Fall",
            email="moussa.fall@ecole.sn", classe="L2",
        )

    def login(self, username):
        self.assertTrue(self.client.login(username=username, password=PASSWORD))

    # --- Visiteur anonyme ---
    def test_anonymous_is_redirected_to_login(self):
        response = self.client.get(reverse("students:list"))
        self.assertRedirects(
            response, "/accounts/login/?next=/students/", fetch_redirect_response=False
        )

    def test_about_page_is_public(self):
        self.assertEqual(self.client.get(reverse("pages:about")).status_code, 200)

    # --- Consultation ---
    def test_consultation_can_read_but_not_create(self):
        self.login("consultation")
        self.assertEqual(self.client.get(reverse("students:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("students:detail", args=[self.awa.id])).status_code, 200)
        self.assertEqual(self.client.get(reverse("students:by_class", args=["L1"])).status_code, 200)
        self.assertEqual(self.client.get(reverse("students:create")).status_code, 403)

    # --- Enseignants ---
    def test_teacher_can_create_and_update(self):
        self.login("enseignant")
        response = self.client.post(reverse("students:create"), VALID_DATA)
        self.assertEqual(response.status_code, 302)
        khady = Student.objects.get(email="khady.gueye@ecole.sn")

        total = Student.objects.count()
        data = dict(VALID_DATA, classe="L2")
        self.client.post(reverse("students:update", args=[khady.id]), data)
        khady.refresh_from_db()
        self.assertEqual(khady.classe, "L2")
        self.assertEqual(Student.objects.count(), total)  # instance=student : pas de doublon

    def test_teacher_cannot_delete(self):
        self.login("enseignant")
        url = reverse("students:delete", args=[self.awa.id])
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url).status_code, 403)
        self.assertTrue(Student.objects.filter(id=self.awa.id).exists())

    # --- Direction ---
    def test_direction_get_delete_only_asks_confirmation(self):
        self.login("direction")
        url = reverse("students:delete", args=[self.awa.id])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Student.objects.filter(id=self.awa.id).exists())

    def test_direction_can_delete_with_post(self):
        self.login("direction")
        self.client.post(reverse("students:delete", args=[self.awa.id]))
        self.assertFalse(Student.objects.filter(id=self.awa.id).exists())

    # --- Validation ---
    def test_duplicate_email_is_refused(self):
        self.login("enseignant")
        total = Student.objects.count()
        data = dict(VALID_DATA, email="awa.diop@ecole.sn")
        response = self.client.post(reverse("students:create"), data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), total)

    def test_invalid_phone_is_refused(self):
        self.login("enseignant")
        total = Student.objects.count()
        data = dict(VALID_DATA, phone="123")
        response = self.client.post(reverse("students:create"), data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Saisir 9 chiffres.")
        self.assertEqual(Student.objects.count(), total)

    def test_phone_with_spaces_is_accepted(self):
        self.login("enseignant")
        data = dict(VALID_DATA, phone="77 123 45 67")
        self.client.post(reverse("students:create"), data)
        self.assertEqual(Student.objects.get(email="khady.gueye@ecole.sn").phone, "771234567")

    # --- Recherche, filtre, 404 ---
    def test_search_and_class_filter(self):
        self.login("consultation")
        response = self.client.get(reverse("students:list"), {"q": "di"})
        self.assertContains(response, "Awa")
        self.assertNotContains(response, "Moussa")
        response = self.client.get(reverse("students:by_class", args=["L2"]))
        self.assertContains(response, "Moussa")
        self.assertNotContains(response, "Awa")
        response = self.client.get(reverse("students:by_class", args=["M1"]))
        self.assertContains(response, "Aucun étudiant inscrit.")

    def test_unknown_student_gives_404(self):
        self.login("direction")
        self.assertEqual(self.client.get("/students/999/").status_code, 404)
