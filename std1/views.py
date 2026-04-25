from django.shortcuts import render, get_object_or_404,redirect
from .forms import StudentForm
from .forms import Student
from  django.contrib import messages


def welcome(request):
    return render(request, 'welcome.html')

def students_post(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)   
        if form.is_valid():
            form.save()
            form = StudentForm()  
    else:
        form = StudentForm()

    return render(request, 'students_form.html', {'form': form})

def student_list(request):
    students = Student.objects.all()
    return render(request, "students_list.html", {"students": students})

def single_list(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, "single_list.html", {"student": student})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        update_student = StudentForm(request.POST, request.FILES, instance=student)
        if update_student.is_valid():
            update_student.save()
            messages.success(request, "Student updated successfully")
            return redirect("student")   
        else:
            messages.error(request, "Student not updated successfully")
    else:
        update_student = StudentForm(instance=student)

    return render(request, "update_student.html", {"update_student": update_student})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully")
        return redirect("student")

    return render(request, "delete_list.html", {"student": student})
    
    
        


