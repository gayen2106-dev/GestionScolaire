from django import forms

from .models import Teacher

ALLOWED_DOMAIN = "@isepat.edu.sn"


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["first_name", "last_name", "email", "subject"]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if not email.endswith(ALLOWED_DOMAIN):
            raise forms.ValidationError(
                f"L'adresse doit se terminer par {ALLOWED_DOMAIN}."
            )
        return email
