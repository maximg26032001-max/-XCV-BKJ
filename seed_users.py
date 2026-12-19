"""
Скрипт для создания пользователей, комментариев и лайков.
Запуск: python seed_users.py
"""
import os
import random
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post, Comment


# ==================== ПОЛЬЗОВАТЕЛИ ====================
USERS = [
    ('anna',    'anna@example.com',    'Anna12345!'),
    ('ivan',    'ivan@example.com',    'Ivan12345!'),
    ('maria',   'maria@example.com',   'Maria12345!'),
    ('peter',   'peter@example.com',   'Peter12345!'),
    ('olga',    'olga@example.com',    'Olga12345!'),
]


# ==================== КОММЕНТАРИИ ====================
COMMENTS = [
    'Отличная статья! Спасибо за подробности.',
    'Очень полезно, узнал много нового.',
    'Согласен с автором на все 100%.',
    'Интересная точка зрения, надо подумать.',
    'Спасибо, что делитесь опытом!',
    'Хорошо написано, легко читается.',
    'Добавьте, пожалуйста, продолжение.',
    'Актуальная тема, спасибо!',
    'Не совсем согласен, но статья интересная.',
    'Сохранил в закладки, буду перечитывать.',
    'Класс! Побольше бы таких материалов.',
    'Мне понравилось, особенно про детали.',
    'Полезная информация, пригодится.',
    'Интересный взгляд на привычные вещи.',
    'Спасибо за статью! Жду новых.',
]


# ==================== ЗАПУСК ====================

def run():
    # 1. Создаём пользователей
    print('📌 Создаём пользователей...')
    created_users = []
    for username, email, password in USERS:
        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email}
        )
        if created:
            user.set_password(password)
            user.save()
            print(f'✅ Создан: {username}')
        else:
            print(f'⚠ Уже есть: {username}')
        created_users.append(user)

    # 2. Раскидываем авторов статей
    print('\n📌 Назначаем авторов статьям...')
    admin = User.objects.filter(is_superuser=True).first()
    posts = list(Post.objects.all())
    all_authors = [admin] + created_users

    for i, post in enumerate(posts):
        # Каждой третьей статье — новый автор
        if i % 3 == 0 and i > 0:
            post.author = all_authors[i % len(all_authors)]
            post.save()
    print(f'✅ Авторы назначены для {len(posts)} статей')

    # 3. Добавляем комментарии
    print('\n📌 Добавляем комментарии...')
    comment_count = 0
    for post in posts:
        # К каждой статье — 1-3 комментария
        num_comments = random.randint(1, 3)
        for _ in range(num_comments):
            author = random.choice(created_users)
            text = random.choice(COMMENTS)
            Comment.objects.create(
                post=post,
                author=author,
                text=text,
            )
            comment_count += 1
    print(f'✅ Добавлено комментариев: {comment_count}')

    # 4. Ставим лайки
    print('\n📌 Ставим лайки...')
    like_count = 0
    for post in posts:
        # Каждой статье — 0-5 лайков
        num_likes = random.randint(0, 5)
        likers = random.sample(created_users, min(num_likes, len(created_users)))
        for user in likers:
            if user not in post.likes.all():
                post.likes.add(user)
                like_count += 1
    print(f'✅ Поставлено лайков: {like_count}')

    print('\n📊 ИТОГ:')
    print(f'  Пользователей: {User.objects.count()}')
    print(f'  Статей: {Post.objects.count()}')
    print(f'  Комментариев: {Comment.objects.count()}')
    print(f'  Лайков (всего): {sum(p.likes.count() for p in Post.objects.all())}')


if __name__ == '__main__':
    run()