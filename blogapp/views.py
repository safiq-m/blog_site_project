from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Post, Comment

@login_required
def post_list(request):
    search = request.GET.get('q')
    posts = Post.objects.all().order_by('-created_at')

    if search:
        posts = posts.filter(title__icontains=search)

    paginator = Paginator(posts, 5)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    return render(request, 'blog/post_list.html', {'posts': posts})


@login_required
def post_create(request):
    if request.method == 'POST':
        Post.objects.create(
            author=request.user,
            title=request.POST['title'],
            content=request.POST['content'],
            image=request.FILES['image']
        )
        return redirect('post_list')
    return render(request, 'blog/post_form.html')


@login_required
def post_update(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)

    if request.method == 'POST':
        post.title = request.POST['title']
        post.content = request.POST['content']

        if 'image' in request.FILES:
            post.image = request.FILES['image']

        post.save()
        return redirect('post_list')

    return render(request, 'blog/post_form.html', {'post': post})


@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)
    post.delete()
    return redirect('post_list')


@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        Comment.objects.create(
            post=post,
            user=request.user,
            text=request.POST['text']
        )
    return redirect('post_list')


@login_required
def delete_comment(request, id):
    comment = get_object_or_404(Comment, id=id, user=request.user)
    comment.delete()
    return redirect('post_list')
