# 🧳 ALX Travel Listings API

A Django RESTful API backend for managing travel listings, bookings, and reviews. Users can register as hosts or travelers, list accommodations, and make or review bookings.

## 🚀 Features

- ✅ JWT-based authentication
- 🏡 Hosts can list and manage properties
- 📅 Travelers can make bookings and leave reviews
- 📄 Swagger/OpenAPI documentation
- 🛠️ Admin panel for content moderation
- 🐇 Celery + RabbitMQ integration (for async tasks)

## 📦 Tech Stack

- **Backend:** Django, Django REST Framework
- **Database:** MySQL
- **Auth:** djangorestframework-simplejwt
- **Docs:** drf-yasg (Swagger)
- **Async Tasks:** Celery with RabbitMQ
- **Environment Management:** `django-environ`

---

## 📂 Project Structure

alx_travel_app/

├── listings/ # Core app with models, views, serializers

│ ├── models.py # User, Listing, Booking, Review

│ ├── views.py

│ ├── serializers.py

│ ├── urls.py

│ └── management/

│ └── commands/

│ └── seed.py # Custom seed script

├── alx_travel_app/

│ ├── settings.py

│ ├── urls.py

│ └── wsgi.py

├── .env # Environment variables
└── requirements.txt


---

## 🧪 Installation & Setup

### 1. Clone the Repo

```bash
git clone https://github.com/yourusername/alx-travel-app.git
cd alx-travel-app
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependenciers
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file:
```dotenv
DEBUG=True
DB_NAME=alx_travel
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=3306
```
### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Seed Sample Data
```bash
python manage.py seed
```
