# Aedion Chat & Media Backend

### Description
**Aedion Chat & Media Backend** is a Django REST API that provides:
- Secure user signup and login with JWT authentication  
- Support for sending **text**, **audio**, **image**, and **document** messages  
- Chat history retrieval with pagination  
- Local file/media storage with file validation  

This project demonstrates a simplified version of the Aedion chat system.

---

## Features
- ✅ User authentication (JWT)  
- ✅ Role-based users (User, Admin, Dermatologist)  
- ✅ Send messages (text, audio, image, or PDF)  
- ✅ Retrieve chat history between two users  
- ✅ Pagination with `limit` and `offset`  
- ✅ Local media storage with validation  
- ✅ Accessible file URLs for uploaded media  

---

## Tech Stack
- **Python 3.10+**
- **Django 5**
- **Django REST Framework**
- **SimpleJWT (JWT authentication)**
- **SQLite (default, can switch to PostgreSQL)**

---

## Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Shullyd7/aedion_backend.git
cd aedion_backend
````

### 2️⃣ Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate     # On macOS/Linux
venv\Scripts\activate        # On Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root with the following values:

```bash
SECRET_KEY=django-insecure-8*ym$gc4&*d4-%p5f&#xlsj+n^=_if74m8oivz7uilteovtn4b
DEBUG=True
MEDIA_ROOT=./media
MEDIA_URL=/media/
```

Make sure your `settings.py` reads from `.env` (via `python-dotenv` or `django-environ`).

---

## Database Setup

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create a superuser (optional):

```bash
python manage.py createsuperuser
```

---

## Run the Development Server

```bash
python manage.py runserver
```

Your API will be available at:

```
http://127.0.0.1:8000/
```

Media files (uploaded images, audio, etc.) will be served at:

```
http://127.0.0.1:8000/media/
```

---

## API Testing

A **Postman Collection** is available in the project root:

```
Aedion.postman_collection.json
```

You can **import this file into Postman** to test the endpoints for:

* User registration (Signup)
* Login (JWT token)
* Send message (text, image, audio, pdf)
* Retrieve chat history with pagination

---

## API Endpoints

| Endpoint                 | Method | Auth | Description                          |
| ------------------------ | ------ | ---- | ------------------------------------ |
| `/api/v1/auth/signup/`    | `POST` | ❌    | User signup                          |
| `/api/v1/auth/login/`       | `POST` | ❌    | Login (JWT access & refresh)         |
| `/api/v1/messages/send/`    | `POST` | ✅    | Send text, audio, or file message    |
| `/api/v1/messages/history/` | `GET`  | ✅    | Fetch chat history between two users |

---

## Media Storage

* Media files are stored locally under `./media/`
* Upload path: `media/messages/<sender_id>/filename.ext`
* Supported formats:

  * **Images:** `.jpg`, `.jpeg`, `.png`
  * **Audio:** `.mp3`, `.m4a`, `.wav`
  * **Documents:** `.pdf`
* Max file size: **10 MB**

---

## License

This project is for **educational and testing purposes**.