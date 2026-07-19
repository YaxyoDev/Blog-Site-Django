from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.db.models import Q

from .forms import RegisterForm, EditProfileForm, PostForm
from .models import User, Post, Comment, Like, Follow, SearchHistory

# Create your views here.

###############################################################
#                       HOME / FEED
###############################################################

@login_required(login_url='login')
def home_view(request):
    user = request.user

    # foydalanuvchi kuzatayotgan kanallar + o'zining postlari
    following_ids = Follow.objects.filter(owner=user).values_list('channel_id', flat=True)
    posts = (
        Post.objects
        .filter(Q(owner__in=following_ids) | Q(owner=user))
        .select_related('owner')
        .prefetch_related('likes', 'comments__owner')
    )

    # joriy foydalanuvchi like bosgan postlar id-lari
    liked_post_ids = set(
        Like.objects.filter(owner=user, post__in=posts).values_list('post_id', flat=True)
    )

    data = {
        'posts': posts,
        'liked_post_ids': liked_post_ids,
        'posts_count': Post.objects.filter(owner=user).count(),
        'followers_count': Follow.objects.filter(channel=user).count(),
        'following_count': Follow.objects.filter(owner=user).count(),
    }
    return render(request, 'dashboard/home.html', context=data)


@login_required(login_url='login')
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, 'Post joylandi!')
            return redirect('home')
        else:
            for errors in form.errors.values():
                for error in errors:
                    messages.error(request, error)
            return render(request, 'dashboard/create_post.html', {'form': form})

    form = PostForm()
    return render(request, 'dashboard/create_post.html', {'form': form})


@login_required(login_url='login')
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.owner != request.user:
        messages.error(request, "Bu postni o'chira olmaysiz")
        return redirect('home')
    if request.method == 'POST':
        post.photo.delete(save=False)
        post.delete()
        messages.success(request, "Post o'chirildi")
    return redirect('my_profile')


@login_required(login_url='login')
def toggle_like_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(owner=request.user, post=post)
    if not created:
        like.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required(login_url='login')
def add_comment_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        text = (request.POST.get('comment_text') or '').strip()
        if text:
            Comment.objects.create(owner=request.user, post=post, comment_text=text)
        else:
            messages.error(request, "Izoh bo'sh bo'lishi mumkin emas")
    return redirect(request.META.get('HTTP_REFERER', 'home'))


###############################################################
#                       SEARCH
###############################################################

@login_required(login_url='login')
def search_view(request):
    query = (request.GET.get('q') or '').strip()
    results = None

    if query:
        results = User.objects.filter(
            Q(username__icontains=query) | Q(full_name__icontains=query)
        ).exclude(id=request.user.id)

        SearchHistory.objects.filter(owner=request.user, query__iexact=query).delete()
        SearchHistory.objects.create(owner=request.user, query=query)

    history = SearchHistory.objects.filter(owner=request.user)[:10]

    data = {
        'query': query,
        'results': results,
        'history': history,
    }
    return render(request, 'dashboard/search.html', context=data)


@login_required(login_url='login')
def clear_search_history_view(request):
    if request.method == 'POST':
        SearchHistory.objects.filter(owner=request.user).delete()
        messages.success(request, 'Qidiruv tarixi tozalandi')
    return redirect('search')


@login_required(login_url='login')
def delete_search_item_view(request, item_id):
    if request.method == 'POST':
        SearchHistory.objects.filter(id=item_id, owner=request.user).delete()
    return redirect('search')


###############################################################
#                       PROFILE
###############################################################

def _profile_context(profile_user, request_user):
    posts = profile_user.posts.all()
    return {
        'profile_user': profile_user,
        'posts': posts,
        'posts_count': posts.count(),
        'followers_count': Follow.objects.filter(channel=profile_user).count(),
        'following_count': Follow.objects.filter(owner=profile_user).count(),
    }


@login_required(login_url='login')
def my_profile_view(request):
    data = _profile_context(request.user, request.user)
    data['is_owner'] = True
    return render(request, 'dashboard/my_profile.html', context=data)


@login_required(login_url='login')
def channel_profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)

    # o'z profiliga so'rasa — my_profile ga yo'naltiramiz
    if profile_user == request.user:
        return redirect('my_profile')

    data = _profile_context(profile_user, request.user)
    data['is_owner'] = False
    data['is_following'] = Follow.objects.filter(
        owner=request.user, channel=profile_user
    ).exists()
    return render(request, 'dashboard/channel_profile.html', context=data)


@login_required(login_url='login')
def toggle_follow_view(request, username):
    channel = get_object_or_404(User, username=username)
    if channel == request.user:
        messages.error(request, "O'zingizni kuzata olmaysiz")
        return redirect('my_profile')

    follow, created = Follow.objects.get_or_create(owner=request.user, channel=channel)
    if not created:
        follow.delete()
    return redirect('channel_profile', username=username)


@login_required(login_url='login')
def edit_profile_view(request):
    user = request.user

    if request.method == 'POST':
        form = EditProfileForm(request.POST, request.FILES, instance=user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Profil yangilandi!')
            return redirect('my_profile')
        else:
            for errors in form.errors.values():
                for error in errors:
                    messages.error(request, error)
            return render(request, 'dashboard/edit_profile.html', {'form': form})

    form = EditProfileForm(instance=user)
    return render(request, 'dashboard/edit_profile.html', {'form': form})


@login_required(login_url='login')
def delete_avatar_view(request):
    if request.method == 'POST':
        user = request.user
        if user.avatar:
            user.avatar.delete(save=True)
            messages.success(request, 'Avatar o\'chirildi!')
        else:
            messages.error(request, 'Avatar mavjud emas')
    return redirect('edit_profile')


###############################################################
#                       AUTH
###############################################################

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            messages.success(request, 'Login muvaffaqiyatli!')
            return redirect('home')
        else:
            messages.error(request, 'Login yoki parol xato')
            return render(request, 'auth/login.html', {'username': username})


    return render(request, 'auth/login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, "Ro'yxatdan o'tdingiz!")
            return redirect('home')

        else:
            for errors in form.errors.values():
                for error in errors:
                    messages.error(request, error)
            data = {
                'form': form
            }
            return render(request, 'auth/register.html', context=data)


    r_form = RegisterForm()
    data = {
        'form': r_form
    }
    return render(request, 'auth/register.html', context=data)

def logout_view(request):
    logout(request)
    return redirect('login')
