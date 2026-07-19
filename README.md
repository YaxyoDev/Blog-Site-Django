# 📝 Django Blog Site

A modern blog application built with **Django** where users can create accounts, share posts, interact with other users, and build their own social network.

## ✨ Features

- 🔐 User Authentication (Register & Login)
- 👤 User Profiles
- 📝 Create, Edit, and Delete Posts
- 🖼️ Upload Images with Posts
- ❤️ Like Posts
- 💬 Comment on Posts
- 👥 Follow / Unfollow Users
- 🔍 Search Users
- 📱 Responsive User Interface

---

## 🛠️ Built With

- Python 3.x
- Django
- HTML5
- CSS3
- Bootstrap
- SQLite (Default)
- Pillow (Image Upload)

---

## 📂 Database Structure

### User

| Field | Type |
|-------|------|
| id | Integer |
| full_name | CharField |
| username | CharField |
| bio | TextField |
| password | CharField |
| avatar | ImageField |
| created_at | DateTimeField |

### Post

| Field | Type |
|-------|------|
| id | Integer |
| owner | ForeignKey(User) |
| photo | ImageField |
| description | TextField |
| created_at | DateTimeField |

### Comment

| Field | Type |
|-------|------|
| id | Integer |
| owner | ForeignKey(User) |
| post | ForeignKey(Post) |
| comment_text | TextField |
| created_at | DateTimeField |

### Like

| Field | Type |
|-------|------|
| id | Integer |
| owner | ForeignKey(User) |
| post | ForeignKey(Post) |
| created_at | DateTimeField |

### Follow

| Field | Type |
|-------|------|
| id | Integer |
| owner | ForeignKey(User) |
| channel | ForeignKey(User) |
| created_at | DateTimeField |

---

## 📄 Pages

- 🏠 Home Page
- 🔍 Search Page
- 👤 Channel Profile
- 🙍 My Profile
- 🔑 Login Page
- 📝 Register Page

### Navigation

```
Navbar
├── Home
├── Search
└── Profile
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/django-blog.git
```

Go to the project directory

```bash
cd django-blog
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Start the development server

```bash
python manage.py runserver
```

Open your browser

```
http://127.0.0.1:8000/
```

---

## 📸 Main Features

- User registration and authentication
- Upload photo posts
- Like and unlike posts
- Comment system
- User profiles
- Follow other users
- Search users
- View own profile
- Responsive layout

---

## 📁 Project Structure

```
django-blog/
│
├── accounts/
├── posts/
├── templates/
├── static/
├── media/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

## 📌 Future Improvements

- Email verification
- Password reset
- Notifications
- Hashtags
- Post bookmarks
- Direct messaging
- Infinite scrolling
- REST API
- Dark Mode

---

## 👨‍💻 Author

Developed with ❤️ using Django.

If you like this project, don't forget to ⭐ the repository.