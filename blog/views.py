from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm, RegisterForm
from .decorators import login_required

from django.contrib.auth import login, logout, authenticate


# READ

def post_list(request):
    posts = Post.objects.all()

    return render(request, 'post_list.html', {
        'posts': posts
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    return render(request, 'post_detail.html', {
        'post': post
    })


# CREATE

@login_required
def post_create(request):

    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('post_list')

    else:
        form = PostForm()

    return render(request, 'post_form.html', {
        'form': form
    })


# UPDATE

@login_required
def post_update(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=post.pk)

    else:
        form = PostForm(instance=post)

    return render(request, 'post_form.html', {
        'form': form
    })


# DELETE

@login_required
def post_delete(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    return render(request, 'post_delete.html', {
        'post': post
    })


# REGISTER

def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            login(request, user)

            return redirect('post_list')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {
        'form': form
    })


# LOGIN

def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('post_list')

    return render(request, 'login.html')


# LOGOUT

def logout_view(request):
    logout(request)
    return redirect('login')