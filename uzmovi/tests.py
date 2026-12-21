from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Cartoon, CartoonTwo, Movie, NewsArticle, TopMovie


class TopMovieHomeTests(TestCase):
    def test_news_articles_open_their_detail_pages(self):
        articles = [
            NewsArticle.objects.create(
                title=f'Yangilik {index}',
                category='Kino',
                image=f'news/{index}.jpg',
                summary=f'Qisqa matn {index}',
            )
            for index in range(1, 5)
        ]

        for article in articles:
            response = self.client.get(reverse('news_detail', args=[article.id]))

            self.assertEqual(response.status_code, 200)
            self.assertTemplateUsed(response, 'news_detail.html')
            self.assertEqual(response.context['article'], article)
            self.assertContains(response, article.title)

    def test_unknown_news_id_returns_404(self):
        response = self.client.get(reverse('news_detail', args=[999]))

        self.assertEqual(response.status_code, 404)

    def test_cartoon_slider_links_to_the_orqa2_page(self):
        response = self.client.get(reverse('home'))
        detail_url = reverse('orqa2')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.content.decode().count(f'href="{detail_url}"'),
            4,
        )
        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, 200)
        self.assertTemplateUsed(detail_response, 'orqa2.html')

    def test_orqa2_displays_username_for_authenticated_user(self):
        user = get_user_model().objects.create_user(
            username='kino-muxlisi',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.get(reverse('orqa2'))

        self.assertContains(response, 'AKKAUNT')
        self.assertContains(response, 'kino-muxlisi')
        self.assertNotContains(response, "Ro'yxatdan o'tish")
        self.assertContains(response, 'data-account-toggle')
        self.assertContains(response, 'id="accountDropdown"')
        self.assertContains(response, 'Chiqish')

    def test_orqa2_keeps_login_links_for_anonymous_user(self):
        response = self.client.get(reverse('orqa2'))

        self.assertContains(response, 'Kirish')
        self.assertContains(response, "Ro'yxatdan o'tish")

    def test_home_displays_username_after_login_by_username(self):
        user = get_user_model().objects.create_user(
            username='kino-muxlisi',
            email='muxlis@example.com',
            password='test-password',
        )

        response = self.client.post(
            reverse('login'),
            {'email': user.username, 'password': 'test-password'},
            follow=True,
        )

        self.assertRedirects(response, reverse('home'))
        self.assertContains(response, 'AKKAUNT')
        self.assertContains(response, 'kino-muxlisi')

    def test_home_displays_username_after_login_by_email(self):
        user = get_user_model().objects.create_user(
            username='email-muxlis',
            email='muxlis@example.com',
            password='test-password',
        )

        response = self.client.post(
            reverse('login'),
            {'email': user.email, 'password': 'test-password'},
            follow=True,
        )

        self.assertRedirects(response, reverse('home'))
        self.assertContains(response, 'email-muxlis')

    def test_invalid_login_redirects_home_with_error_message(self):
        response = self.client.post(
            reverse('login'),
            {'email': 'nobody', 'password': 'wrong-password'},
            follow=True,
        )

        self.assertContains(response, 'Login yoki parol xato.')
        self.assertContains(response, 'loginModal" class="login-modal active"')
        self.assertNotContains(response, 'AKKAUNT')

    def test_home_keeps_cartoon_groups_separate(self):
        first_cartoon = Cartoon.objects.create(
            title='Birinchi multfilm',
            image='cartoons/first.jpg',
        )
        second_cartoons = [
            CartoonTwo.objects.create(
                title='Birinchi sarlavha',
                category='Premyera',
                image='cartoons-two/first.jpg',
                position=1,
            ),
            CartoonTwo.objects.create(
                title='Ikkinchi sarlavha',
                category='Gollivud olami',
                image='cartoons-two/first.jpg',
                position=2,
            ),
            CartoonTwo.objects.create(
                title='Uchinchi sarlavha',
                category='Premyera',
                image='cartoons-two/second.jpg',
                position=3,
            ),
            CartoonTwo.objects.create(
                title='To‘rtinchi sarlavha',
                category='Marvel va DC olami',
                image='cartoons-two/second.jpg',
                position=4,
            ),
        ]

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['cartoon_movies']), [first_cartoon])
        self.assertEqual(list(response.context['cartoon_movies_2']), second_cartoons)
        self.assertContains(response, '<h2 class="text-white text-base md:text-lg font-bold tracking-tight">\n          Multfilmlar\n')
        self.assertContains(response, 'Premyera')
        self.assertContains(response, 'Gollivud olami')
        self.assertContains(response, 'Marvel va DC olami')
        self.assertContains(response, '/media/cartoons/first.jpg')
        content = response.content.decode()
        self.assertEqual(content.count('/media/cartoons-two/first.jpg'), 2)
        self.assertEqual(content.count('/media/cartoons-two/second.jpg'), 2)
        self.assertGreater(
            content.index('/media/cartoons-two/second.jpg'),
            content.index('Kino yangiliklari'),
        )
        self.assertNotIn('cartoonTwoSwiper', content)

    def test_cartoon_two_cards_open_id_detail_pages(self):
        cartoon = CartoonTwo.objects.create(
            title='Ikkinchi multfilm',
            category='Premyera',
            image='cartoons-two/detail.jpg',
            position=1,
        )

        home_response = self.client.get(reverse('home'))
        detail_url = reverse('cartoon_two_detail', args=[cartoon.id])

        self.assertContains(home_response, f'href="{detail_url}"')

        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, 200)
        self.assertTemplateUsed(detail_response, 'cartoon_detail.html')
        self.assertEqual(detail_response.context['cartoon'], cartoon)
        self.assertContains(detail_response, cartoon.title)

    def test_admin_lists_cartoon_images_under_multfilmlar_two_label(self):
        admin_user = get_user_model().objects.create_superuser(
            username='cartoon-admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)
        CartoonTwo.objects.create(
            title='Admin multfilm',
            category='Premyera',
            image='cartoons-two/admin.jpg',
            position=1,
        )

        response = self.client.get(reverse('admin:uzmovi_cartoontwo_changelist'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Multfilmlar 2')
        self.assertContains(response, 'Premyera')
        self.assertContains(response, '<img src="/media/cartoons-two/admin.jpg"')

    def test_home_displays_active_top_movies_in_admin_order(self):
        TopMovie.objects.create(
            title='Ikkinchi kino',
            content_type=TopMovie.ContentType.FILM,
            image='top-movies/second.jpg',
            position=2,
        )
        TopMovie.objects.create(
            title='Birinchi serial',
            content_type=TopMovie.ContentType.SERIAL,
            image='top-movies/first.jpg',
            position=1,
        )
        TopMovie.objects.create(
            title='Yashirin kino',
            content_type=TopMovie.ContentType.MULTFILM,
            image='top-movies/hidden.jpg',
            position=0,
            is_active=False,
        )

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [movie['title'] for movie in response.context['top_movies']],
            ['Birinchi serial', 'Ikkinchi kino'],
        )
        self.assertContains(response, '/media/top-movies/first.jpg')
        self.assertNotContains(response, 'Yashirin kino')


class MovieViewTests(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(
            movie_id='movie-101',
            short_name='Sample',
            title='Sample Film',
            genre='Drama',
            country='Uzbekistan',
            year='2026',
            lang='Uzbek',
            duration='100 min',
            age='12+',
            poster='https://example.com/poster.jpg',
        )

    def test_movie_page_displays_search_result(self):
        response = self.client.get(reverse('movie_view'), {'search': 'sample'})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['current_movie'], self.movie)
        self.assertContains(response, 'Sample Film')

    def test_movie_page_selects_movie_by_id(self):
        response = self.client.get(reverse('movie_view'), {'id': self.movie.movie_id})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['current_movie'], self.movie)
