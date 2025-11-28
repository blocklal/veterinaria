from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.db import IntegrityError
from .forms import CustomUserCreationForm

# Create your views here.



def signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html', {'form': CustomUserCreationForm()})

    else:
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            try:
                user = form.save(commit=False)
                user.email = form.cleaned_data['email']
                user.save()
                login(request, user)


                return redirect('mis_mascotas')
            except IntegrityError:
                return render(request, 'signup.html', {
                    'form': CustomUserCreationForm(),
                    'error': 'El usuario ya existe'
                })
        else:
            return render(request, 'signup.html', {
                'form': form,
                'error': 'Datos inválidos'
            })
        
def signin(request):

    if request.method == 'GET':
        return render(request, 'signin.html',
            {'form': AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST['username'],
            password=request.POST['password'])
        if user is None:
            return render(request, 'signin.html',
            {'form': AuthenticationForm(),
            'error': 'El usuario o la contraseña son incorrectos'})
        else:
            login(request, user)
            return redirect('mis_mascotas')

def signout(request):
    logout(request)
    return redirect('signin')
