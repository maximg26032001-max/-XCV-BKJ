from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.utils.text import slugify
from .models import Post, Comment
from .forms import PostForm, CommentForm


def post_list(request):
    """Главная страница — список статей с поиском, сортировкой, пагинацией"""
    posts = Post.objects.all()

    query = request.GET.get('q')
    if query:
        posts = posts.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

    sort = request.GET.get('sort', 'new')
    if sort == 'old':
        posts = posts.order_by('created_at')
    elif sort == 'title':
        posts = posts.order_by('title')
    else:
        posts = posts.order_by('-created_at')

    paginator = Paginator(posts, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/post_list.html', {
        'page_obj': page_obj,
        'query': query,
        'sort': sort,
    })


def post_detail(request, pk):
    """Страница одной статьи + комментарии"""
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()

    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': form,
    })


# ============ CRUD статей ============

class PostCreateView(LoginRequiredMixin, CreateView):
    """Создание статьи"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.slug = slugify(form.instance.title, allow_unicode=True)
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Редактирование статьи — только автор"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Удаление статьи — только автор"""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')

    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user


# ============ Комментарии и лайки ============

@login_required
def comment_delete(request, pk):
    """Удаление своего комментария (или админом — любого)"""
    comment = get_object_or_404(Comment, pk=pk)
    if comment.author == request.user or request.user.is_staff:
        post_pk = comment.post.pk
        comment.delete()
        return redirect('blog:post_detail', pk=post_pk)
    return redirect('blog:post_detail', pk=comment.post.pk)


@login_required
def toggle_like(request, pk):
    """Поставить / убрать лайк"""
    post = get_object_or_404(Post, pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('blog:post_detail', pk=post.pk)