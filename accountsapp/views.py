from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        # prevent duplicate usernames
        if User.objects.filter(username=request.POST['username']).exists():
            return render(
                request,
                'accountsapp/register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password'],
            email=request.POST['email'],
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name']
        )

        # save extra profile data
        user.profile.phone = request.POST['phone']
        user.profile.save()

        login(request, user)
        return redirect('post_list')

    return render(request, 'accountsapp/register.html')


@login_required
def profile(request):
    return render(request, 'accountsapp/profile.html')


@login_required
def profile_update(request):
    if request.method == 'POST':
        request.user.first_name = request.POST['first_name']
        request.user.last_name = request.POST['last_name']
        request.user.email = request.POST['email']
        request.user.profile.phone = request.POST['phone']

        if 'profile_pic' in request.FILES:
            request.user.profile.profile_pic = request.FILES['profile_pic']

        request.user.save()
        request.user.profile.save()

        return redirect('profile')

    return render(request, 'accountsapp/profile_update.html')

