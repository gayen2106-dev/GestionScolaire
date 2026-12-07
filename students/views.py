from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


@login_required
@permission_required("students.view_student", raise_exception=True)
def student_list(request):
    query = request.GET.get("q", "")
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(first_name__icontains=query) | Q(last_name__icontains=query)
        )
    context = {"students": students, "query": query}
    return render(request, "students/student_list.html", context)


@login_required
@permission_required("students.view_student", raise_exception=True)
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {"student": student}
    return render(request, "students/student_detail.html", context)


@login_required
@permission_required("students.view_student", raise_exception=True)
def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)
    context = {"students": students, "classe": classe}
    return render(request, "students/student_list.html", context)


@login_required
@permission_required("students.add_student", raise_exception=True)
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, "Étudiant inscrit.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm()
    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Inscrire un étudiant"},
    )


@login_required
@permission_required("students.change_student", raise_exception=True)
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Étudiant modifié.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm(instance=student)
    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Modifier un étudiant"},
    )


@login_required
@permission_required("students.delete_student", raise_exception=True)
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Étudiant supprimé.")
        return redirect("students:list")
    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student},
    )
