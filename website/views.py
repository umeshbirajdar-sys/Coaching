
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Student, Course
from .forms import StudentForm, CourseForm


def home(request):
    return render(request, 'website/home.html')


def courses(request):
    return render(request, 'website/courses.html')


def contact(request):
    return render(request, 'website/contact.html')


def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')

        return render(request, 'website/login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'website/login.html')


@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('login')

    return render(request, 'website/admin_dashboard.html')


def logout_page(request):
    logout(request)
    return redirect('login')


@login_required
def course_list(request):
    if not request.user.is_staff:
        return redirect('login')

    courses = Course.objects.all().order_by('-id')

    return render(request, 'website/manage_courses.html', {
        'courses': courses
    })


@login_required
def add_course(request):
    if not request.user.is_staff:
        return redirect('login')

    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('manage_courses')
    else:
        form = CourseForm()

    return render(request, 'website/course_form.html', {
        'form': form,
        'title': 'Add Course'
    })


@login_required
def edit_course(request, course_id):
    if not request.user.is_staff:
        return redirect('login')

    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect('manage_courses')
    else:
        form = CourseForm(instance=course)

    return render(request, 'website/course_form.html', {
        'form': form,
        'title': 'Edit Course'
    })


@login_required
def delete_course(request, course_id):
    if not request.user.is_staff:
        return redirect('login')

    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        course.delete()
        return redirect('manage_courses')

    return render(request, 'website/delete_course.html', {
        'course': course
    })
