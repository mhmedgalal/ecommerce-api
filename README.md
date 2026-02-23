# Ecommerce API – Django REST Framework

A simple RESTful API for an e-commerce store built with Django and Django REST Framework.  
Supports product management, categories, and basic order handling so any frontend (web or mobile) can use it.

## Features

- CRUD operations for products (list, create, retrieve, update, delete).
- CRUD operations for categories.
- Basic order handling (create orders, link products to orders).
- Browsable API interface provided by Django REST Framework.
- Admin panel to manage products, categories, and orders.

## Tech Stack

- Python 3.x
- Django
- Django REST Framework
- SQLite (for development database)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mhmedgalal/ecommerce-api.git
cd ecommerce-api
2. Create virtual environment
bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate
3. Install dependencies
bash
pip install -r requirements.txt
(لو مفيش requirements.txt لسه، تقدر تضيفه بعدين باستخدام pip freeze > requirements.txt.)

4. Apply migrations
bash
python manage.py migrate
5. Create superuser
bash
python manage.py createsuperuser
6. Run development server
bash
python manage.py runserver
API هتبقى شغالة على:

Base URL: http://127.0.0.1:8000/

Example Endpoints
(غيّر المسارات دي لو مختلفة عندك في المشروع.)

GET /api/products/ – List all products.

POST /api/products/ – Create a new product.

GET /api/products/{id}/ – Retrieve single product.

PUT/PATCH /api/products/{id}/ – Update product.

DELETE /api/products/{id}/ – Delete product.

GET /api/categories/ – List all categories.

POST /api/categories/ – Create a new category.

GET /api/categories/{id}/ – Retrieve single category.

PUT/PATCH /api/categories/{id}/ – Update category.

DELETE /api/categories/{id}/ – Delete category.

POST /api/orders/ – Create a new order.

GET /api/orders/{id}/ – Get order details.

Project Structure
text
ecommerce-api/
├── ecommerce_api/      # Project settings & URLs
├── store/              # App with models, serializers, views, urls
├── manage.py
└── README.md
How it works
Product model يحتوي على الحقول الأساسية مثل: name, price, description, category, stock.

Category model لتنظيم المنتجات تحت تصنيفات مختلفة.

Order و OrderItem (لو موجودين) لتمثيل الطلبات والمنتجات داخل كل طلب.

Django REST Framework serializers و views لتحويل البيانات إلى JSON واستهلاكها من أي عميل (frontend أو موبايل).

Future Improvements
إضافة نظام مصادقة (JWT أو Token) لحماية بعض الـ endpoints.

إضافة cart و checkout حقيقيين للطلبات.

إضافة pagination و filtering للمنتجات (مثل البحث بالاسم أو الفئة أو السعر).

توثيق الـ API باستخدام Swagger / DRF Spectacular.

License
This project is for learning purposes.
Feel free to fork and extend it for your own e-commerce experiments.
