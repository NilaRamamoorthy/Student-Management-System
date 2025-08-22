# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Enrollment
from .forms import StudentForm, EnrollmentForm

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    enrollments = student.enrollments.all()
    return render(request, "students/student_detail.html", {"student": student, "enrollments": enrollments})

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/add_student.html", {"form": form})

def add_enrollment(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save(commit=False)
            enrollment.student = student
            enrollment.save()
            return redirect("student_detail", pk=student.id)
    else:
        form = EnrollmentForm()
    return render(request, "students/add_enrollment.html", {"form": form, "student": student})
