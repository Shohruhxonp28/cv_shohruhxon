import os
import django
import sys
from datetime import date

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
default_settings = (
    'config.settings.production'
    if os.environ.get('RENDER')
    else 'config.settings.development'
)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', default_settings)
django.setup()

from django.contrib.auth.models import User
from apps.core.models import SiteSettings, Profile, SocialLink, Translation
from apps.portfolio.models import SkillCategory, Skill, Experience, Education, LearningItem, Achievement
from apps.projects.models import Project, ProjectTechnology
from apps.blog.models import BlogCategory, BlogTag, BlogPost
from apps.cv.models import CVSettings

def seed_data():
    print("Seeding database...")
    
    # 1. Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'adminpass123')
        print("- Superuser 'admin' created (password: adminpass123)")
    else:
        print("- Superuser already exists")
    admin_user = User.objects.get(username='admin')

    # 2. Site Settings
    settings = SiteSettings.load()
    settings.site_name = "Shohruhxon | Python Developer"
    settings.meta_description_uz = "Shohruhxon - Python/Django backend dasturchi. Ishonchli veb-ilovalar, API va raqamli mahsulotlarni yaratish."
    settings.meta_description_en = "Shohruhxon - Python/Django Backend Developer. Building reliable web applications, APIs and digital products."
    settings.meta_description_ru = "Шохруххон - Python/Django бэкенд разработчик. Разработка надежных веб-приложений, API и цифровых продуктов."
    settings.save()
    print("- Site Settings populated")

    # 3. Profile
    profile = Profile.load()
    profile.name = "Shohruhxon"
    profile.professional_title_uz = "Python / Django / Backend dasturchi"
    profile.professional_title_en = "Python / Django / Backend Developer"
    profile.professional_title_ru = "Python / Django / Бэкенд разработчик"
    
    profile.short_bio_uz = "Men ishonchli backend tizimlar va ma'lumotlar bazalarini loyihalash bilan shug'ullanadigan dasturchiman. Django, FastAPI va PostgreSQL yordamida ishlashni yoqtiraman."
    profile.short_bio_en = "I am a backend developer specializing in building reliable, secure backend systems and databases using Python, Django, FastAPI, and PostgreSQL."
    profile.short_bio_ru = "Я бэкенд-разработчик, специализирующийся на проектировании надежных и безопасных серверных систем на Python, Django, FastAPI и PostgreSQL."
    
    profile.full_biography_uz = "Murakkab biznes muammolarga sodda va samarali yechim topishga intilaman. Django va asinxron Python modellarini ishlab chiqishda boy tajribaga egaman."
    profile.full_biography_en = "Committed to delivering clean, scalable backend systems with optimized database structures. Rich experience in writing robust Django APIs and asynchronous engines."
    profile.full_biography_ru = "Стремлюсь находить простые и эффективные решения сложных бизнес-задач. Опыт разработки надежных Django API и асинхронных скриптов."
    
    profile.resume_headline_uz = "Kengayuvchan va xavfsiz backend arxitekturalarini loyihalash."
    profile.resume_headline_en = "Designing clean, highly scalable and secure backend architectures."
    profile.resume_headline_ru = "Проектирование чистых, масштабируемых и безопасных бэкенд-архитектур."
    
    profile.location = "Tashkent, Uzbekistan"
    profile.email = "shohruhxon@example.com"
    profile.phone = "+998 90 123 45 67"
    
    # Custom status tags
    profile.system_status = "ONLINE"
    profile.currently_building_uz = "Django asosidagi veb-platformalar"
    profile.currently_building_en = "Django-based web platforms"
    profile.currently_building_ru = "Веб-платформы на Django"

    profile.focus_uz = "Backend API-lar va Ma'lumotlar bazasini optimallashtirish"
    profile.focus_en = "Backend APIs & Database Optimization"
    profile.focus_ru = "Бэкенд API и оптимизация баз данных"

    profile.stack_uz = "Python × Django × PostgreSQL"
    profile.stack_en = "Python × Django × PostgreSQL"
    profile.stack_ru = "Python × Django × PostgreSQL"
    
    profile.availability_uz = "Yangi loyihalar uchun ochiq"
    profile.availability_en = "Available for opportunities"
    profile.availability_ru = "Доступен для предложений"

    profile.developer_status_uz = "Ishlamoqda"
    profile.developer_status_en = "Active"
    profile.developer_status_ru = "Активен"
    profile.save()
    print("- Profile populated")

    # 4. Social Links
    SocialLink.objects.all().delete()
    SocialLink.objects.create(name="GitHub", url="https://github.com", icon="fab fa-github", order=1)
    SocialLink.objects.create(name="LinkedIn", url="https://linkedin.com", icon="fab fa-linkedin", order=2)
    SocialLink.objects.create(name="Telegram", url="https://t.me", icon="fab fa-telegram", order=3)
    print("- Social Links populated")

    # 5. UI Translations
    Translation.objects.all().delete()
    ui_keys = [
        ("Home", "Bosh sahifa", "Home", "Главная"),
        ("About", "Men haqimda", "About", "О себе"),
        ("Experience", "Tajriba", "Experience", "Опыт"),
        ("Projects", "Loyihalar", "Projects", "Проекты"),
        ("Skills", "Ko'nikmalar", "Skills", "Навыки"),
        ("Education", "Ta'lim", "Education", "Образование"),
        ("Achievements", "Yutuqlar", "Achievements", "Достижения"),
        ("Blog", "Blog", "Blog", "Блог"),
        ("CV", "Rezyume", "Resume", "Резюме"),
        ("Contact", "Aloqa", "Contact", "Контакты"),
        ("Download CV", "Rezyumeni yuklab olish", "Download CV", "Скачать резюме"),
        ("Status", "Status", "Status", "Статус"),
        ("Sitemap", "Sayt xaritasi", "Sitemap", "Карта сайта"),
        ("Connect", "Bog'lanish", "Connect", "Связаться"),
        ("All rights reserved.", "Barcha huquqlar himoyalangan.", "All rights reserved.", "Все права защищены."),
        ("Built with Python + Django", "Python + Django da yaratilgan", "Built with Python + Django", "Создано на Python + Django"),
        ("Education_And_Learning", "Ta'lim va O'rganish", "Education & Learning", "Образование и Обучение"),
        ("Get_In_Touch", "Men bilan bog'lanish", "Get In Touch", "Связаться со мной"),
        ("Send_Message", "Xabar yuborish", "Send Message", "Отправить сообщение")
    ]
    for key, uz, en, ru in ui_keys:
        Translation.objects.create(key=key, text_uz=uz, text_en=en, text_ru=ru)
    print("- UI Translations populated")

    # 6. Skill Categories & Skills
    SkillCategory.objects.all().delete()
    cat_prog = SkillCategory.objects.create(name_uz="Dasturlash tillari", name_en="Programming Languages", name_ru="Языки программирования", icon="fas fa-terminal", order=1)
    cat_back = SkillCategory.objects.create(name_uz="Backend texnologiyalar", name_en="Backend Technologies", name_ru="Бэкенд технологии", icon="fas fa-server", order=2)
    cat_db = SkillCategory.objects.create(name_uz="Ma'lumotlar bazasi", name_en="Databases & Storage", name_ru="Базы данных", icon="fas fa-database", order=3)
    cat_tools = SkillCategory.objects.create(name_uz="Asboblar & Devops", name_en="Tools & Deployment", name_ru="Инструменты и Девопс", icon="fas fa-tools", order=4)

    Skill.objects.create(category=cat_prog, name="Python", icon="devicon-python-plain", level=5, years_of_experience=4, description_uz="Tizimlar, API-lar va ma'lumotlar bilan ishlash uchun asosiy til.", description_en="Primary language for backend systems, data pipelines and REST APIs.", description_ru="Основной язык для серверной логики, обработки данных и REST API.", order=1)
    Skill.objects.create(category=cat_prog, name="JavaScript", icon="devicon-javascript-plain", level=3, years_of_experience=2, description_uz="Interaktiv frontend elementlari uchun.", description_en="Used for dynamic client-side interactions.", description_ru="Используется для динамических взаимодействий на стороне клиента.", order=2)
    
    Skill.objects.create(category=cat_back, name="Django", icon="devicon-django-plain", level=5, years_of_experience=3, description_uz="Monolitik va kengayuvchan tizimlar yaratish.", description_en="Core framework for building monolithic and scalable web projects.", description_ru="Основной фреймворк для разработки монолитных серверных решений.", order=1)
    Skill.objects.create(category=cat_back, name="FastAPI", icon="devicon-fastapi-plain", level=4, years_of_experience=2, description_uz="Tezkor asinxron API yaratish.", description_en="High performance asynchronous microservices.", description_ru="Высокопроизводительные асинхронные микросервисы.", order=2)

    Skill.objects.create(category=cat_db, name="PostgreSQL", icon="devicon-postgresql-plain", level=5, years_of_experience=3, description_uz="Ma'lumotlar bazasi arxitekturasi va optimallashtirish.", description_en="Database architecture, indexing, and complex queries optimization.", description_ru="Архитектура баз данных, индексация и оптимизация сложных запросов.", order=1)
    
    Skill.objects.create(category=cat_tools, name="Git / GitHub", icon="devicon-github-original", level=5, years_of_experience=4, description_uz="Kod versiyasini boshqarish tizimlari.", description_en="Version control and repository management systems.", description_ru="Управление версиями кода и совместная разработка.", order=1)
    Skill.objects.create(category=cat_tools, name="Docker", icon="devicon-docker-plain", level=4, years_of_experience=2, description_uz="Ilovalarni konteynerlashtirish.", description_en="Containerizing applications for consistent deployment.", description_ru="Контейнеризация приложений для развертывания.", order=2)
    print("- Skills and Categories populated")

    # 7. Experience
    Experience.objects.all().delete()
    exp1 = Experience.objects.create(
        company="Tech Innovation Lab",
        position_uz="Katta backend dasturchi",
        position_en="Senior Backend Developer",
        position_ru="Старший бэкенд разработчик",
        location_uz="Toshkent, O'zbekiston",
        location_en="Tashkent, Uzbekistan",
        location_ru="Ташкент, Узбекистан",
        start_date=date(2024, 5, 1),
        is_current=True,
        description_uz="Django va PostgreSQL asosidagi keng ko'lamli loyihalarni boshqarish, API tezkorligini optimallashtirish.",
        description_en="Leading backend architecture design for high-load platforms, optimizing REST API performance and database queries.",
        description_ru="Руководство архитектурой серверных платформ, оптимизация производительности REST API и запросов к БД.",
        responsibilities_uz="- API loyihalash va hujjatlashtirish\n- Ma'lumotlar bazasi so'rovlarini optimallashtirish",
        responsibilities_en="- REST API design and Swagger documentation\n- Query optimization and indexing strategies",
        responsibilities_ru="- Проектирование REST API\n- Оптимизация запросов и индексов",
        achievements_uz="API tezligini indexlar yordamida 45% ga yaxshiladim.",
        achievements_en="Improved overall API response times by 45% using database index tuning.",
        achievements_ru="Улучшил производительность API на 45% с помощью тюнинга индексов.",
        technologies="Django, FastAPI, PostgreSQL, Docker, Redis"
    )
    
    exp2 = Experience.objects.create(
        company="Global Software Solutions",
        position_uz="Backend dasturchi",
        position_en="Junior Backend Developer",
        position_ru="Младший бэкенд разработчик",
        location_uz="Samarqand, O'zbekiston",
        location_en="Samarkand, Uzbekistan",
        location_ru="Самарканд, Узбекистан",
        start_date=date(2022, 9, 1),
        end_date=date(2024, 4, 30),
        is_current=False,
        description_uz="Telegram botlar va ma'lumotlar bazasi modellarini yaratish, admin panellarini integratsiya qilish.",
        description_en="Developed Telegram bots, maintained database schemas, and integrated third-party payment systems.",
        description_ru="Разработка Telegram ботов, поддержка схем баз данных и интеграция платежных систем.",
        responsibilities_uz="- Telegram bot tizimlarini loyihalash\n- To'lov tizimlari integratsiyasi",
        responsibilities_en="- Telegram bot flows development\n- Integration of Click and Payme gateways",
        responsibilities_ru="- Разработка ботов Telegram\n- Интеграция платежных шлюзов",
        technologies="Python, Django, Sqlite, Git"
    )
    print("- Experiences populated")

    # 8. Education & Learning Items (No Certificates)
    Education.objects.all().delete()
    edu1 = Education.objects.create(
        university_uz="Toshkent Axborot Texnologiyalari Universiteti",
        university_en="Tashkent University of Information Technologies",
        university_ru="Ташкентский Университет Информационных Технологий",
        degree_uz="Bakalavr",
        degree_en="Bachelor",
        degree_ru="Бакалавр",
        field_uz="Kompyuter muhandisligi",
        field_en="Computer Engineering",
        field_ru="Компьютерная инженерия",
        start_date=date(2018, 9, 1),
        end_date=date(2022, 6, 30),
        is_current=False,
        description_uz="Kompyuter tarmoqlari, tizimli dasturlash, algoritmlar va ma'lumotlar tuzilishi bo'yicha tahsil oldim.",
        description_en="Focused on network architecture, algorithms, operating systems, and computer engineering fundamentals.",
        description_ru="Изучал основы сетевых технологий, алгоритмы, операционные системы и проектирование систем."
    )

    LearningItem.objects.all().delete()
    LearningItem.objects.create(
        title_uz="Django REST Framework chuqur kurs",
        title_en="Django REST Framework Masterclass",
        title_ru="Продвинутый Django REST Framework",
        category_uz="Kurs",
        category_en="Course",
        category_ru="Курс",
        date=date(2023, 3, 1),
        description_uz="API xavfsizligi, testlash va serializerlar optimallashtirish bo'yicha mustaqil malaka oshirish kursi.",
        description_en="Advanced study of serializers, viewsets, authentication and API performance tuning.",
        description_ru="Углубленное изучение сериализаторов, вьюсетов, авторизации и оптимизации работы API.",
        order=1
    )
    print("- Education and Learning Items populated")

    # 9. Achievements
    Achievement.objects.all().delete()
    ach1 = Achievement.objects.create(
        title_uz="Tashkent Hackathon 2024 G'olibi",
        title_en="Tashkent Hackathon 2024 Winner",
        title_ru="Победитель Ташкентского Хакатона 2024",
        description_uz="48 soat ichida sun'iy intellektga asoslangan chatbot loyihasini ishlab chiqib 1-o'rinni egalladik.",
        description_en="Won 1st place among 50 teams by building an AI-powered smart educational assistant.",
        description_ru="Завоевали 1-е место, разработав умного бота-помощника на базе AI для сферы образования.",
        date=date(2024, 2, 15),
        organization_uz="IT Park Uzbekistan",
        organization_en="IT Park Uzbekistan",
        organization_ru="IT Park Узбекистан"
    )
    print("- Achievements populated")

    # 10. Projects
    Project.objects.all().delete()
    p1 = Project.objects.create(
        title="Duovel Real Estate",
        slug="duovel",
        short_description_uz="Ko'chmas mulk va ijara platformasi.",
        short_description_en="Modern real estate marketplace and rental platform.",
        short_description_ru="Современная платформа для аренды недвижимости.",
        cover_image="projects/covers/duovel.jpg",
        status_uz="Yakunlangan",
        status_en="Completed",
        status_ru="Завершен",
        start_date=date(2023, 6, 1),
        end_date=date(2023, 12, 15),
        role_uz="Lead Backend Dasturchi",
        role_en="Lead Backend Developer",
        role_ru="Ведущий бэкенд разработчик",
        github_url="https://github.com",
        live_demo_url="https://example.com",
        featured=True,
        problem_uz="Foydalanuvchilar real-vaqtdagi uchrashuvlarni brokerlar bilan muvofiqlashtirishda muammolarga duch kelishayotgan edi.",
        problem_en="Brokers and renters faced difficulties coordinating scheduling and handling property bookings dynamically in real-time.",
        problem_ru="Брокеры и арендаторы сталкивались с трудностями координации и динамического бронирования недвижимости в реальном времени.",
        solution_uz="Asinxron Django WebSocket va Celery vazifalar yordamida real vaqtda bron qilish tizimini yaratdik.",
        solution_en="Created a robust booking engine with asynchronous notification triggers via WebSocket and background tasks.",
        solution_ru="Создали надежный движок бронирования с асинхронными триггерами уведомлений через веб-сокеты и фоновые задачи.",
        challenges_uz="Bazaviy so'rovlarni optimallashtirish va xavfsiz to'lov tizimlarini integratsiya qilish qiyinchilik tug'dirdi.",
        challenges_en="Integrating double-booking validation rules concurrently and resolving high-concurrency race conditions.",
        challenges_ru="Параллельная интеграция правил предотвращения двойного бронирования и устранение состояний гонки.",
        results_uz="Natijada uchrashuvlar bekor qilinishi 30% ga kamaydi va bron qilish soni ko'paydi.",
        results_en="Successfully reduced booking scheduling conflicts by 98% and boosted property bookings count by 30%.",
        results_ru="Успешно сократили конфликты расписаний на 98% и увеличили бронирования недвижимости на 30%."
    )
    ProjectTechnology.objects.create(project=p1, name="Django REST Framework", icon="devicon-django-plain")
    ProjectTechnology.objects.create(project=p1, name="PostgreSQL", icon="devicon-postgresql-plain")
    
    p2 = Project.objects.create(
        title="Movie Bot v2",
        slug="movie-bot",
        short_description_uz="Kino va tarjimalarni qidirish uchun Telegram bot.",
        short_description_en="Advanced Telegram movie bot with inline search.",
        short_description_ru="Продвинутый Телеграм бот для поиска фильмов.",
        cover_image="projects/covers/movie_bot.jpg",
        status_uz="Faol",
        status_en="Active",
        status_ru="Активен",
        start_date=date(2024, 1, 10),
        role_uz="Backend & Bot Muhandisi",
        role_en="Backend & Bot Engineer",
        role_ru="Бэкенд и разработчик бота",
        github_url="https://github.com",
        featured=True,
        problem_uz="Katta hajmdagi kontentni foydalanuvchilar qidirganda kechikishlar yuzaga kelayotgan edi.",
        problem_en="Users experienced slow movie search results when querying large text titles concurrently.",
        problem_ru="Пользователи сталкивались с медленным поиском при одновременных запросах по названиям фильмов.",
        solution_uz="PostgreSQL pg_trgm indeksini yoqdik va asinxron qidiruv qurdik.",
        solution_en="Leveraged PostgreSQL pg_trgm trigram indices and optimized query paths using asyncpg driver.",
        solution_ru="Использовали триграммные индексы pg_trgm в PostgreSQL и оптимизировали пути запросов через asyncpg.",
        challenges_uz="Katta guruhlarda bot tezkorligini ta'minlash.",
        challenges_en="Handling peak load limits of Telegram API rate limits during mass broadcasts.",
        challenges_ru="Обработка пиковых нагрузок лимитов Telegram API во время массовых рассылок.",
        results_uz="Qidiruv tezligi 0.1 soniyagacha tushirildi va foydalanuvchilar soni oshdi.",
        results_en="Reduced query speed to under 100ms and scaled user base to over 50,000 active monthly sessions.",
        results_ru="Сократили время запроса до 100 мс и увеличили базу пользователей до 50 000 активных сессий."
    )
    ProjectTechnology.objects.create(project=p2, name="Python", icon="devicon-python-plain")
    ProjectTechnology.objects.create(project=p2, name="PostgreSQL", icon="devicon-postgresql-plain")
    print("- Projects populated")

    # 11. Blog Categories, Tags, Posts
    BlogCategory.objects.all().delete()
    cat_dev = BlogCategory.objects.create(name_uz="Dasturlash", name_en="Software Engineering", name_ru="Разработка ПО", slug="software-engineering")
    
    BlogTag.objects.all().delete()
    tag_django = BlogTag.objects.create(name="Django", slug="django")
    tag_postgres = BlogTag.objects.create(name="PostgreSQL", slug="postgresql")
    
    BlogPost.objects.all().delete()
    post1 = BlogPost.objects.create(
        title_uz="Django REST API uchun eng yaxshi amaliyotlar",
        title_en="Django REST API Best Practices for Scale",
        title_ru="Лучшие практики для Django REST API",
        slug="django-rest-api-best-practices",
        excerpt_uz="Tezkor va xavfsiz REST API-lar yaratishda e'tibor qaratilishi kerak bo'lgan asosiy arxitektura tamoyillari.",
        excerpt_en="Core architecture principles and query optimization patterns for building secure, high-throughput REST APIs.",
        excerpt_ru="Основные принципы архитектуры и оптимизации запросов для создания безопасных и масштабируемых REST API.",
        content_uz="""REST API-larni to'g'ri loyihalash kengayuvchanlik va xavfsizlik garovidir. 

[TOC]

## 1. N+1 So'rovlar muammosini hal qilish
Django ORM-da `select_related` va `prefetch_related` dan foydalanmaslik ma'lumotlar bazasiga keraksiz so'rovlarni keltirib chiqaradi. 

Masalan:
```python
# To'g'ri yondashuv
queryset = Project.objects.select_related('category').prefetch_related('tags')
```

## 2. Serializerlarni optimallashtirish
Ko'p hollarda Serializer metodlari bazaga so'rov yuborishi mumkin. Biz ularni method maydonlari o'rniga annotation yordamida tezlashtirishimiz mumkin.""",
        content_en="""Designing REST APIs correctly is the key to scalability, security, and developer convenience.

[TOC]

## 1. Preventing N+1 Queries
Always optimize database queries using `select_related` for ForeignKeys and `prefetch_related` for ManyToMany fields.

Example:
```python
# Recommended query pattern
queryset = Project.objects.select_related('category').prefetch_related('tags')
```

## 2. Serializer Field Optimization
Avoid calling database queries inside `SerializerMethodField`. Use ORM annotations instead.""",
        content_ru="""Правильное проектирование REST API — ключ к масштабируемости, безопасности и удобству поддержки.

[TOC]

## 1. Предотвращение проблемы N+1 запросов
Всегда оптимизируйте запросы, используя `select_related` для внешних ключей и `prefetch_related` для связей многие-ко-многим.

Пример:
```python
# Оптимальный шаблон запроса
queryset = Project.objects.select_related('category').prefetch_related('tags')
```

## 2. Оптимизация полей сериализатора
Избегайте выполнения запросов к БД внутри `SerializerMethodField`. Используйте аннотации ORM.""",
        cover_image="blog/covers/drf.jpg",
        category=cat_dev,
        status="published",
        pub_date=django.utils.timezone.now(),
        featured=True,
        author=admin_user,
        seo_title_uz="Django REST API Eng yaxshi amaliyotlar",
        seo_title_en="Django REST API Best Practices Guide",
        seo_title_ru="Практическое руководство по Django REST API"
    )
    post1.tags.add(tag_django)
    print("- Blog posts populated")

    # 12. CV Settings
    cv = CVSettings.load()
    cv.cv_template = "minimal"
    cv.summary_uz = "Ishonchli va tezkor veb platformalar hamda asinxron xabarlar almashinish tizimlarini quruvchi backend mutaxassis."
    cv.summary_en = "High-performing Python developer with strong expertise in PostgreSQL optimization and Django architectures."
    cv.summary_ru = "Специалист по бэкенду, создающий надежные веб-платформы и асинхронные системы очередей."
    
    cv.selected_experiences.add(exp1, exp2)
    cv.selected_projects.add(p1, p2)
    cv.selected_skills.add(*list(Skill.objects.all()))
    cv.selected_education.add(edu1)
    cv.selected_achievements.add(ach1)
    cv.save()
    print("- CV Settings populated")
    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed_data()
