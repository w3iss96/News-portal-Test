# Импорт необходимых моделей
from django.contrib.auth.models import User
from news.models import Author, Category, Post, PostCategory, Comment


# 1. Создать двух пользователей
user1 = User.objects.create_user(username='ivan_ivanov', password='password123')
user2 = User.objects.create_user(username='maria_petrova', password='password456')

# 2. Создать два объекта модели Author, связанные с пользователями
author1 = Author.objects.create(user=user1, rating=0)
author2 = Author.objects.create(user=user2, rating=0)

# 3. Добавить 4 категории в модель Category
cat1 = Category.objects.create(name='Спорт')
cat2 = Category.objects.create(name='Политика')
cat3 = Category.objects.create(name='Наука')
cat4 = Category.objects.create(name='Технологии')

# 4. Добавить 2 статьи и 1 новость
post1 = Post.objects.create(
    author=author1,
    post_type='AR',  # статья
    title='Достижения российских спортсменов на Олимпиаде',
    text='В этом году наши атлеты показали выдающиеся результаты... (полный текст статьи)',
    rating=0
)
post2 = Post.objects.create(
    author=author1,
    post_type='AR',  # статья
    title='Новые законопроекты в сфере образования',
    text='Парламент рассмотрел ряд инициатив, направленных на модернизацию системы... (полный текст статьи)',
    rating=0
)
post3 = Post.objects.create(
    author=author2,
    post_type='NW',  # новость
    title='Презентация нового смартфона от Apple',
    text='Компания Apple представила флагманскую модель с революционными характеристиками... (полный текст новости)',
    rating=0
)

# 5. Присвоить категории (у одной статьи — 2 категории)
post1.categories.add(cat1)  # Спорт
post2.categories.add(cat2, cat3)  # Политика и Наука
post3.categories.add(cat4)  # Технологии


# 6. Создать как минимум 4 комментария к разным объектам Post
comment1 = Comment.objects.create(
    post=post1,
    user=user2,
    text='Отличная статья! Очень вдохновляюще.',
    rating=0
)
comment2 = Comment.objects.create(
    post=post2,
    user=user1,
    text='Интересно, но хотелось бы больше деталей.',
    rating=0
)
comment3 = Comment.objects.create(
    post=post3,
    user=user1,
    text='Не могу дождаться выхода модели!',
    rating=0
)
comment4 = Comment.objects.create(
    post=post3,
    user=user2,
    text='Цена, скорее всего, будет заоблачной.',
    rating=0
)

# 7. Применить like() и dislike() для корректировки рейтингов
# Для постов
post1.like()      # +1
post1.like()      # +1 → итого: +2
post2.dislike()   # −1
post3.like()      # +1
post3.like()      # +1 → итого: +2

# Для комментариев
comment1.like()     # +1
comment2.dislike()   # −1
comment3.like()     # +1
comment4.like()     # +1

# 8. Обновить рейтинги авторов
author1.update_rating()  # Пересчитывает рейтинг на основе статей, своих комментариев и комментариев к своим статьям
author2.update_rating()

# 9. Вывести username и рейтинг лучшего пользователя
best_author = Author.objects.order_by('-rating').first()
print(f'Лучший автор: {best_author.user.username}, Рейтинг: {best_author.rating}')

# 10. Вывести данные лучшей статьи (по рейтингу)
best_post = Post.objects.order_by('-rating').first()
print(f'''
Дата добавления: {best_post.time_create}
Автор: {best_post.author.user.username}
Рейтинг: {best_post.rating}
Заголовок: {best_post.title}
Превью: {best_post.preview()}
''')

# 11. Вывести все комментарии к лучшей статье
comments_to_best_post = Comment.objects.filter(post=best_post)
for comment in comments_to_best_post:
    print(f'''
    Дата: {comment.created}
    Пользователь: {comment.user.username}
    Рейтинг: {comment.rating}
    Текст: {comment.text}
    ''')