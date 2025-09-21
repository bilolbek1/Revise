from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash, get_user_model
from django.contrib.auth.decorators import login_required
from .models import Product, Customer, Course, CustomerCourse
from .forms import RegisterForm, LoginForm, ProductFrom, PasswordChangingForm
from django.contrib import messages
from notification.models import Notification

# Create your views here.


@login_required(login_url='login')
def home(request):
    if request.method == 'GET':
        products = Product.objects.all()
        user = request.user
        notes = Notification.objects.filter(user=user, status='active')
        count_notes = len(notes)
        context = {
            "products": products,
            "count_notes": count_notes
        }
        return render(request, 'home.html', context)
    

def register(request):
    if request.method == 'GET':
        form_name = RegisterForm()

        context = {
            "form_name": form_name
        }
        return render(request, 'register.html', context)
    
    if request.method == 'POST':
        form_name =  RegisterForm(data=request.POST)
        if form_name.is_valid():
            form_name.save()
            return redirect('login')
        else:
            context = {
                'form_name': form_name
            }
            return render(request, 'register.html', context)
        



def loginvi(request):
    form = LoginForm(data=request.POST)
    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            context = {
            'form': form
        }
        return render(request, 'login.html', context)
    else:
        context = {
            'form': form
        }
        return render(request, 'login.html', context)
    

def create_product(request):
    if request.method == 'GET':
        form = ProductFrom()
        context = {
            'form': form
        }
        return render(request, 'create.html', context)
    if request.method == 'POST':
        form = ProductFrom(data=request.POST)
        if form.is_valid():
            Product.objects.create(
                owner = request.user,
                name = form.cleaned_data['name'],
                price = form.cleaned_data['price'],
                brand = form.cleaned_data['brand']
            )
            return redirect('home')
        else:
            context = {
                'form': form
            }
            return render(request, 'create.html', context)



def edit_product(request, pk):
    if request.method == 'GET':
        product = Product.objects.get(pk=pk)
        form = ProductFrom(instance=product)
        context = {
            'form': form,
            'product': product
        }
        return render(request, 'edit.html', context)
    else:
        product = Product.objects.get(pk=pk)
        form = ProductFrom(instance=product,
                           data=request.POST,
                           files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('read', kwargs={'pk': product.pk}))
        else:
            form = ProductFrom(instance=request.POST)
            context = {
                'form': form
            }
            return render(request, 'edit.html', context)



def get_product(request, pk):
    if request.method == "GET":
        product = Product.objects.get(pk=pk)
        context = {
            'product': product
        }
        return render(request, 'read.html', context)
    


def delete_product(request, pk):
    if request.method == 'POST':
        product = Product.objects.get(pk=pk)
        product.delete()
        return redirect('home')    



def logoutvi(request):
    logout(request)
    return redirect('login')




def change_password(request):
    if request.method == 'POST':
        form = PasswordChangingForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'You have successfully changed your password!')
            return redirect('home')
        else:
            context = {
            'form': form
        }
        return render(request, 'password_change.html', context)
        
    else:
        form = PasswordChangingForm(user=request.user)
        context = {
            'form': form
        }
        return render(request, 'password_change.html', context)
    



def course_vi(request):
    if request.method == 'GET':
        user = request.user
        # user1 = user.objects.get(username=request.user.username)
        c_courses = CustomerCourse.objects.filter(customer_id=user)
        courses = []
        for i in c_courses:
            coursess = Course.objects.get(id=i.course_id_id)
            courses.append(coursess) 
        context = {
            'courses': courses
        }
        return render(request, 'course.html', context)