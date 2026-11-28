from django.shortcuts import render
from .models import Student
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.db.models import Count
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


from django.contrib import messages

@login_required(login_url='login')

def register_student(request):
    if request.method == 'POST':
        Student.objects.create(
            student_name=request.POST.get('student_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            gender=request.POST.get('gender'),
            department=request.POST.get('department'),
            date_of_birth=request.POST.get('date_of_birth'),
            address=request.POST.get('address')
        )

        messages.success(request, 'Student added successfully!')
        return redirect('student_list')

    return render(request, 'register.html')
@login_required(login_url='login')
def student_list(request):

    students = Student.objects.all()

    total_students = Student.objects.count()

    department_count = Student.objects.exclude(
        department__isnull=True
    ).exclude(
        department__exact=''
    ).values('department').distinct().count()
    department_stats = Student.objects.values(
    'department'
).annotate(
    total=Count('id')
).order_by('department')

    context = {
        'students': students,
        'total_students': total_students,
        'department_count': department_count,
        'department_stats': department_stats,
    }

    return render(request, 'student_list.html', context)

@login_required(login_url='login')
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.student_name = request.POST.get('student_name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.gender = request.POST.get('gender')
        student.department = request.POST.get('department')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.address = request.POST.get('address')

        student.save()

        messages.success(request, 'Student details updated successfully!')
        return redirect('student_list')

    return render(request, 'edit_student.html', {'student': student})



@login_required(login_url='login')
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()

        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')

    return render(request, 'delete_student.html', {'student': student})


@login_required(login_url='login')
def search_student(request):

    query = request.GET.get('q', '').strip()

    students = Student.objects.filter(
        student_name__icontains=query
    ) | Student.objects.filter(
        email__icontains=query
    ) | Student.objects.filter(
        department__icontains=query
    )

    total_students = Student.objects.count()

    department_count = Student.objects.exclude(
        department__isnull=True
    ).exclude(
        department__exact=''
    ).values('department').distinct().count()

    context = {
        'students': students,
        'query': query,
        'total_students': total_students,
        'department_count': department_count,
    }

    return render(request, 'student_list.html', context)
@login_required(login_url='login')
def dashboard(request):

    total_students = Student.objects.count()

    department_stats = Student.objects.values(
        'department'
    ).annotate(
        total=Count('id')
    )

    recent_students = Student.objects.order_by(
        '-id'
    )[:5]

    context = {
        'total_students': total_students,
        'department_stats': department_stats,
        'recent_students': recent_students,
    }

    return render(request, 'dashboard.html', context)
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('student_list')

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')
def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('student_list')
def register_user(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'register_user.html', {'form': form})