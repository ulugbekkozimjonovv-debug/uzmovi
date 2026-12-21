from django.db import models

class Story(models.Model):
    img = models.ImageField(upload_to='story')
    story_nom = models.CharField(max_length=100)

    def __str__(self):
        return self.story_nom


class Main_banner(models.Model):
    img = models.ImageField(upload_to="banner")
    banner_nom = models.CharField(max_length=100)
    banner_text = models.TextField()

    def __str__(self):
        return self.banner_nom


class TopMovie(models.Model):
    class ContentType(models.TextChoices):
        FILM = 'FILM', 'Film'
        SERIAL = 'SERIAL', 'Serial'
        MULTFILM = 'MULTFILM', 'Multfilm'

    title = models.CharField(max_length=200, verbose_name='Nomi')
    content_type = models.CharField(
        max_length=10,
        choices=ContentType.choices,
        verbose_name='Turi',
    )
    image = models.ImageField(upload_to='top-movies', verbose_name='Rasm')
    position = models.PositiveSmallIntegerField(default=1, verbose_name='Tartib raqami')
    is_active = models.BooleanField(default=True, verbose_name='Ko‘rsatilsin')

    class Meta:
        ordering = ('position', 'id')
        verbose_name = 'TOP 10 kino'
        verbose_name_plural = 'TOP 10 kinolar'

    def __str__(self):
        return self.title


class Cartoon(models.Model):
    title = models.CharField(max_length=200, verbose_name='Nomi')
    image = models.ImageField(upload_to='cartoons', verbose_name='Rasm')
    position = models.PositiveSmallIntegerField(default=1, verbose_name='Tartib raqami')
    is_active = models.BooleanField(default=True, verbose_name='Ko‘rsatilsin')

    class Meta:
        ordering = ('position', 'id')
        verbose_name = 'Multfilm'
        verbose_name_plural = 'Multfilmlar'

    def __str__(self):
        return self.title


class CartoonTwo(models.Model):
    title = models.CharField(max_length=200, verbose_name='Nomi')
    category = models.CharField(
        max_length=100,
        default='Multfilm 2',
        verbose_name='Kategoriya',
    )
    image = models.ImageField(upload_to='cartoons-two', verbose_name='Rasm')
    position = models.PositiveSmallIntegerField(default=1, verbose_name='Tartib raqami')
    is_active = models.BooleanField(default=True, verbose_name='Ko‘rsatilsin')

    class Meta:
        ordering = ('position', 'id')
        verbose_name = 'Multfilm 2'
        verbose_name_plural = 'Multfilmlar 2'

    def __str__(self):
        return self.title


class NewsArticle(models.Model):
    title = models.CharField(max_length=255, verbose_name='Sarlavha')
    category = models.CharField(max_length=100, verbose_name='Kategoriya')
    image = models.ImageField(upload_to='news', verbose_name='Rasm')
    summary = models.CharField(max_length=500, verbose_name='Qisqa matn')
    paragraphs = models.TextField(blank=True, verbose_name='Maqola matni')
    published_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Chop etilgan sana',
    )
    views_count = models.PositiveIntegerField(default=0, verbose_name='Ko‘rishlar')
    position = models.PositiveSmallIntegerField(default=1, verbose_name='Tartib raqami')
    is_featured = models.BooleanField(default=False, verbose_name='Bosh yangilik')
    is_active = models.BooleanField(default=True, verbose_name='Ko‘rsatilsin')

    class Meta:
        ordering = ('position', 'id')
        verbose_name = 'Yangilik'
        verbose_name_plural = 'Yangiliklar'

    def __str__(self):
        return self.title

    @property
    def paragraph_list(self):
        return [text.strip() for text in self.paragraphs.splitlines() if text.strip()]



class Categoriya(models.Model):
    kiyno_Categoriyasi = models.CharField(max_length=100)

    def __str__(self):
        return self.kiyno_Categoriyasi


class Janri(models.Model):
    Janri = models.CharField(max_length=100)

    def __str__(self):
        return self.Janri


class Yili(models.Model):
    Yili = models.CharField(max_length=100)

    def __str__(self):
        return self.Yili


class Mamlakati(models.Model):
    Mamlakat = models.CharField(max_length=100)

    def __str__(self):
        return self.Mamlakat

class Movies(models.Model):
    img = models.ImageField(upload_to='movies')
    nomi = models.CharField(max_length=100)
    categoriya = models.ForeignKey(Categoriya, on_delete=models.CASCADE)
    janri = models.ForeignKey(Janri, on_delete=models.CASCADE)
    yili = models.ForeignKey(Yili, on_delete=models.CASCADE)
    mamlakati = models.ForeignKey(Mamlakati, on_delete=models.CASCADE)

    def __str__(self):
        return self.nomi


class Movie(models.Model):
    movie_id = models.CharField(max_length=20, unique=True)
    short_name = models.CharField(max_length=100)
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=255)
    country = models.CharField(max_length=100)
    year = models.CharField(max_length=10)
    lang = models.CharField(max_length=50)
    duration = models.CharField(max_length=50)
    age = models.CharField(max_length=10)
    poster = models.URLField(max_length=500)

    def __str__(self):
        return f"ID: {self.movie_id} - {self.short_name}"