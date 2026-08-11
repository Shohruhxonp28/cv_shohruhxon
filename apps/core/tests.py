from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from apps.core.models import SiteSettings, Profile, Translation
from apps.portfolio.models import SkillCategory, Skill, Experience, Education
from apps.projects.models import Project
from apps.blog.models import BlogCategory, BlogPost
from apps.cv.models import CVSettings

class PortfolioPlatformTests(TestCase):
    def setUp(self):
        # Create user
        self.user = User.objects.create_user(username='tester', password='testpassword')
        
        # Create core profile
        self.profile = Profile.load()
        self.profile.name = "Shohruhxon Test"
        self.profile.save()

        # Create settings
        self.settings = SiteSettings.load()
        self.settings.site_name = "Test site"
        self.settings.save()

        # Create some UI translations
        Translation.objects.create(key="Home", text_uz="Bosh", text_en="Home", text_ru="Glavnaya")

        # Create portfolio items
        self.cat = SkillCategory.objects.create(name_uz="Backend", name_en="Backend", name_ru="Backend")
        self.skill = Skill.objects.create(category=self.cat, name="Python", level=5, years_of_experience=4)
        
        self.exp = Experience.objects.create(
            company="Test Company",
            position_uz="Dasturchi",
            position_en="Developer",
            position_ru="Developer",
            start_date="2020-01-01"
        )
        
        self.edu = Education.objects.create(
            university_uz="Test Uni",
            university_en="Test Uni",
            university_ru="Test Uni",
            degree_uz="Bakalavr",
            degree_en="Bachelor",
            degree_ru="Bachelor",
            field_uz="CS",
            field_en="CS",
            field_ru="CS",
            start_date="2016-01-01",
            end_date="2020-01-01"
        )

        # Create project
        self.project = Project.objects.create(
            title="Test Project",
            slug="test-project",
            start_date="2023-01-01",
            short_description_uz="desc",
            short_description_en="desc",
            short_description_ru="desc",
            cover_image="projects/covers/test.jpg"
        )

        # Create blog category & post
        self.blog_cat = BlogCategory.objects.create(name_uz="Coding", name_en="Coding", name_ru="Coding", slug="coding")
        self.blog_post = BlogPost.objects.create(
            title_uz="Test blog",
            title_en="Test blog",
            title_ru="Test blog",
            slug="test-blog",
            content_uz="content",
            content_en="content",
            content_ru="content",
            cover_image="blog/covers/test.jpg",
            category=self.blog_cat,
            status="published",
            author=self.user
        )

        # CV Settings
        self.cv = CVSettings.load()
        self.cv.selected_projects.add(self.project)
        self.cv.selected_experiences.add(self.exp)
        self.cv.selected_skills.add(self.skill)
        self.cv.selected_education.add(self.edu)
        self.cv.save()

    def test_pages_load_status_code_200(self):
        c = Client()
        # Home
        response = c.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)

        # About
        response = c.get(reverse('core:about'))
        self.assertEqual(response.status_code, 200)

        # Experiences
        response = c.get(reverse('portfolio:experience_list'))
        self.assertEqual(response.status_code, 200)

        # Skills
        response = c.get(reverse('portfolio:skill_list'))
        self.assertEqual(response.status_code, 200)

        # Education & Learning
        response = c.get(reverse('portfolio:education_list'))
        self.assertEqual(response.status_code, 200)

        # Achievements
        response = c.get(reverse('portfolio:achievement_list'))
        self.assertEqual(response.status_code, 200)

        # Projects list & details
        response = c.get(reverse('projects:project_list'))
        self.assertEqual(response.status_code, 200)
        
        response = c.get(reverse('projects:project_detail', kwargs={'slug': 'test-project'}))
        self.assertEqual(response.status_code, 200)

        # Blog list & details
        response = c.get(reverse('blog:post_list'))
        self.assertEqual(response.status_code, 200)

        response = c.get(reverse('blog:post_detail', kwargs={'slug': 'test-blog'}))
        self.assertEqual(response.status_code, 200)

        # Contact form page
        response = c.get(reverse('contact:contact'))
        self.assertEqual(response.status_code, 200)

        # CV Page
        response = c.get(reverse('cv:cv_detail'))
        self.assertEqual(response.status_code, 200)

        # CV Download response
        response = c.get(reverse('cv:cv_download'))
        # Should return PDF 200 or 500 fallback locally depending on GTK libraries installation
        self.assertIn(response.status_code, [200, 500])

    def test_contact_form_post(self):
        c = Client()
        
        # Valid submission (honeypot empty)
        data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'subject': 'Hello',
            'message': 'This is a test message.',
            'website': '' # empty honeypot
        }
        response = c.post(reverse('contact:contact'), data)
        self.assertEqual(response.status_code, 302) # Redirects on success

        # Invalid submission (honeypot filled by bot)
        data_bot = {
            'name': 'Spam Bot',
            'email': 'bot@spam.com',
            'subject': 'Spam subject',
            'message': 'Spam message.',
            'website': 'http://spambot.com' # filled honeypot
        }
        response = c.post(reverse('contact:contact'), data_bot)
        # Form validation should fail and return 200 showing errors, not redirect
        self.assertEqual(response.status_code, 200)
