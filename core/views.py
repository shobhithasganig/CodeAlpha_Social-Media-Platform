from django.shortcuts import render, redirect
from .models import Post
from .models import Like
from .models import Comment
from django.contrib.auth.models import User
from .models import Follow
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required


def home(request):

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {'posts': posts})


@login_required
def create_post(request):

    if request.method == "POST":

        content = request.POST.get('content')

        image = request.FILES.get('image')

        video = request.FILES.get('video')

        Post.objects.create(

            user=request.user,

            content=content,

            image=image,

            video=video

        )

        return redirect('home')

    return render(request, 'create_post.html')

def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    like, created = Like.objects.get_or_create(

        post=post,

        user=request.user

    )

    return redirect('home')

def add_comment(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == "POST":

        text = request.POST.get('text')

        Comment.objects.create(

            post=post,

            user=request.user,

            text=text

        )

    return redirect('home')

from django.shortcuts import get_object_or_404


def delete_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.user == post.user:

        post.delete()

    return redirect('home')

def profile(request, username):

    user_profile = User.objects.get(username=username)

    posts = Post.objects.filter(user=user_profile)

    followers = Follow.objects.filter(following=user_profile).count()

    following = Follow.objects.filter(follower=user_profile).count()

    is_following = False

    if request.user.is_authenticated:

        is_following = Follow.objects.filter(

            follower=request.user,

            following=user_profile

        ).exists()

    context = {

        'user_profile': user_profile,

        'posts': posts,

        'followers': followers,

        'following': following,

        'is_following': is_following

    }

    return render(request, 'profile.html', context)

def follow_user(request, username):

    user_to_follow = User.objects.get(username=username)

    follow, created = Follow.objects.get_or_create(

        follower=request.user,

        following=user_to_follow

    )

    if not created:

        follow.delete()

    return redirect('profile', username=username)

def signup(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('home')

    else:

        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})



def user_login(request):

    if request.method == "POST":

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:

            login(request, user)

            return redirect('home')

    return render(request, 'login.html')



def user_logout(request):

    logout(request)

    return redirect('home')

def search_user(request):

    username = request.GET.get('username')

    users = User.objects.filter(username__icontains=username)

    return render(request,'search.html',{'users':users})

@login_required
def delete_profile(request):

    user = request.user

    user.delete()

    return redirect('home')