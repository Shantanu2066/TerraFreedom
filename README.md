# TerraFreedom 🚀

**Where Ideas Take Flight** - A modern, sleek social media platform built with Django and Tailwind CSS.

![Django](https://img.shields.io/badge/Django-5.2-green?logo=django)
![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.0-38B2AC?logo=tailwind-css)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📖 Overview

TerraFreedom is a lightweight, Twitter-like social media application that allows users to:
- Share thoughts and ideas in 240 characters or less
- Upload and share images with posts
- Like and comment on posts
- Follow other users
- View personalized profiles
- Engage with a vibrant community

## ✨ Features

### Core Features
- **🔐 Authentication System**
  - User registration with username validation
  - Secure login/logout functionality
  - Django's built-in authentication

- **📝 Post Management**
  - Create posts with text (240 character limit)
  - Upload images with posts
  - Rich text formatting support
  - Delete your own posts
  - Real-time character counter

- **💬 Social Interactions**
  - Like/unlike posts
  - Comment on posts
  - View post engagement metrics
  - Interactive UI with instant feedback

- **👤 User Profiles**
  - Customizable user profiles
  - Bio, location, and avatar support
  - View user's posts and activity
  - Follower/following system
  - Profile statistics

- **🎨 Beautiful UI/UX**
  - Modern, sleek design with Tailwind CSS
  - Responsive layout for all devices
  - Gradient backgrounds and glass effects
  - Smooth animations and transitions
  - Hover effects and interactive elements

- **🔧 Admin Panel**
  - Full Django admin integration
  - Manage all posts, users, and content
  - View and moderate uploaded media
  - Comprehensive content management

## 🛠️ Tech Stack

- **Backend**: Django 5.2
- **Frontend**: Tailwind CSS 3.0 (CDN)
- **JavaScript**: Alpine.js for interactivity
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Image Processing**: Pillow
- **Configuration**: python-decouple

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/TerraFreedom.git
cd TerraFreedom
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py migrate
```

### Step 5: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account for accessing `/admin`.

### Step 6: Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser to see the application! 🎉

## 🚀 Usage

### For Users

1. **Landing Page**: Visit the homepage to see the beautiful landing page
2. **Sign Up**: Create a new account by clicking "Sign Up"
3. **Log In**: Access your account with your credentials
4. **Create Posts**: Share your thoughts from the homepage
5. **Engage**: Like and comment on posts from other users
6. **Profile**: View and customize your profile

### For Administrators

1. Visit `http://127.0.0.1:8000/admin/`
2. Log in with your superuser credentials
3. Manage:
   - Users and Profiles
   - Posts and Comments
   - Likes and Follows
   - Uploaded Media

## 📁 Project Structure

```
TerraFreedom/
├── core/                   # Core app (landing, auth)
│   ├── views.py           # Landing, login, signup views
│   ├── urls.py            # Core URL patterns
│   └── templates/         # Core templates
├── posts/                 # Posts app (main features)
│   ├── models.py          # Post, Like, Comment models
│   ├── views.py           # Post CRUD operations
│   ├── urls.py            # Posts URL patterns
│   ├── admin.py           # Admin configuration
│   └── templates/         # Posts templates
├── users/                 # Users app (profiles)
│   ├── models.py          # Profile, Follow models
│   └── admin.py           # User admin configuration
├── templates/             # Global templates
│   ├── base.html          # Base template with Tailwind
│   ├── core/              # Core app templates
│   └── posts/             # Posts app templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User uploaded content
│   ├── posts/             # Post images
│   └── avatars/           # User avatars
├── terrafreedom/          # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── .gitignore            # Git ignore rules
```

## 🎨 Design Philosophy

TerraFreedom is designed with these principles in mind:

1. **Simplicity**: Clean, intuitive interface that anyone can use
2. **Performance**: Fast page loads and responsive interactions
3. **Aesthetics**: Beautiful gradients, smooth animations, and modern design
4. **Accessibility**: Responsive design that works on all devices
5. **Extensibility**: Clean code structure for easy feature additions

## 🔒 Security Features

- CSRF protection on all forms
- Secure password hashing with Django's built-in system
- User authentication required for posting
- Post deletion limited to post owners
- SQL injection prevention through Django ORM
- XSS protection through template auto-escaping

## 🌟 Future Enhancements

Potential features for future versions:

- [ ] Real-time notifications
- [ ] Direct messaging system
- [ ] Hashtag support and trending topics
- [ ] Advanced search functionality
- [ ] User mentions (@username)
- [ ] Email verification
- [ ] Password reset functionality
- [ ] Repost/share functionality
- [ ] Bookmarks/saved posts
- [ ] Dark mode toggle
- [ ] Multiple image uploads per post
- [ ] Video upload support
- [ ] User verification badges
- [ ] Advanced analytics dashboard

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Built with ❤️ using Django and Tailwind CSS

## 🙏 Acknowledgments

- Django framework for the robust backend
- Tailwind CSS for the beautiful styling
- Alpine.js for lightweight interactivity
- The open-source community for inspiration

## 📞 Support

If you have any questions or run into issues, please:
- Open an issue on GitHub
- Check the Django documentation: https://docs.djangoproject.com/
- Review the Tailwind CSS docs: https://tailwindcss.com/docs

---

**Made with Django 🐍 | Styled with Tailwind 🎨 | Built for Connection 🤝**
