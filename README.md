# Ring Shop Backend

This project is a Django-based backend for an e-commerce ring shop. It uses PostgreSQL as its database and provides a powerful administration panel for managing products, including creating, viewing, updating, and deleting them. It is designed to be used with a frontend application through the database.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/def-erfan/RingShop.git
cd RingShop
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the prompts to choose a username, email (optional), and password.

### 6. Run the development server

```bash
python manage.py runserver
```

### 7. Access the admin panel

Open your browser and go to:

```
http://127.0.0.1:8000/admin/
```

Log in using the superuser credentials you created.

You're ready to manage your products!
