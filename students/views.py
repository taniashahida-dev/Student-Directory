from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    query = request.GET.get('q')
    if query:
        students = Student.objects.filter(name__icontains=query) | Student.objects.filter(roll__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'students/index.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        roll = request.POST.get('roll')
        department = request.POST.get('department')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        
        Student.objects.create(
            name=name,
            roll=roll,
            department=department,
            email=email,
            phone=phone
        )
        return redirect('student_list')
    return render(request, 'students/add_student.html')

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
