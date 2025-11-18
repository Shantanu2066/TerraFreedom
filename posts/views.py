from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Like, Comment
from django.views.decorators.http import require_POST


@login_required
def home(request):
    """Homepage feed showing all posts"""
    posts = Post.objects.all().select_related('author', 'author__profile')
    for post in posts:
        post.user_has_liked = post.is_liked_by(request.user)
    return render(request, 'posts/home.html', {'posts': posts})


@login_required
def create_post(request):
    """Create a new post"""
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        image = request.FILES.get('image')

        if not content:
            messages.error(request, 'Post content cannot be empty.')
            return redirect('home')

        if len(content) > 240:
            messages.error(request, 'Post cannot exceed 240 characters.')
            return redirect('home')

        post = Post.objects.create(
            author=request.user,
            content=content,
            image=image
        )
        messages.success(request, 'Post created successfully!')
        return redirect('home')

    return redirect('home')


@login_required
@require_POST
def delete_post(request, post_id):
    """Delete a post (owner only)"""
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('home')

    post.delete()
    messages.success(request, 'Post deleted successfully!')
    return redirect('home')


@login_required
@require_POST
def like_post(request, post_id):
    """Like/unlike a post"""
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    return JsonResponse({
        'liked': liked,
        'likes_count': post.likes_count
    })


@login_required
@require_POST
def add_comment(request, post_id):
    """Add a comment to a post"""
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get('content', '').strip()

    if not content:
        messages.error(request, 'Comment cannot be empty.')
        return redirect('home')

    if len(content) > 240:
        messages.error(request, 'Comment cannot exceed 240 characters.')
        return redirect('home')

    Comment.objects.create(
        user=request.user,
        post=post,
        content=content
    )
    messages.success(request, 'Comment added successfully!')
    return redirect('home')


@login_required
def user_profile(request, username):
    """View user profile"""
    from django.contrib.auth.models import User
    from users.models import Profile

    user = get_object_or_404(User, username=username)
    profile = user.profile
    posts = user.posts.all()

    # Check if current user is following this profile
    is_following = False
    if request.user.is_authenticated and request.user != user:
        from users.models import Follow
        is_following = Follow.objects.filter(
            follower=request.user.profile,
            following=profile
        ).exists()

    context = {
        'profile_user': user,
        'profile': profile,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'posts/profile.html', context)
