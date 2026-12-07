from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


@login_required
@permission_required("teachers.view_teacher", raise_exception=True)
def teacher_list(request):
    context = {"teachers": Teacher.objects.all()}
    return render(request, "teachers/teacher_list.html", context)


@login_required
@permission_required("teachers.add_teacher", raise_exception=True)
def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Enseignant ajouté.")
            return redirect("teachers:list")
    else:
        form = TeacherForm()
    return render(
        request,
        "teachers/teacher_form.html",
        {"form": form, "title": "Ajouter un enseignant"},
    )


@login_required
@permission_required("teachers.change_teacher", raise_exception=True)
def teacher_update(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, "Enseignant modifié.")
            return redirect("teachers:list")
    else:
        form = TeacherForm(instance=teacher)
    return render(
        request,
        "teachers/teacher_form.html",
        {"form": form, "title": "Modifier un enseignant"},
    )


@login_required
@permission_required("teachers.delete_teacher", raise_exception=True)
def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Enseignant supprimé.")
        return redirect("teachers:list")
    return render(
        request,
        "teachers/teacher_confirm_delete.html",
        {"teacher": teacher},
    )
