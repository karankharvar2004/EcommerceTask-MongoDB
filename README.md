# 🛒 E-Commerce API (Django + MongoDB)

A fully functional **E-commerce backend API** built using **Django REST Framework** and **MongoDB (MongoEngine)**.
This project demonstrates how to integrate Django with a NoSQL database and build scalable APIs.

---

## 🚀 Features

* 🧾 Product Management (CRUD)
* 🛍️ Cart System (Add / Remove Items)
* 🧮 Dynamic Cart Total Calculation
* 💳 Checkout System
* ⚡ MongoDB Integration (No migrations required)
* 🔐 Environment Variable Support (.env)
* 🧠 Clean & Modular Architecture
* ❌ Proper Error Handling (No crashes)

---

## 🧱 Tech Stack

* **Backend:** Django, Django REST Framework
* **Database:** MongoDB
* **ODM:** MongoEngine
* **Tools:** Postman
* **Environment Management:** python-dotenv

---

## 📁 Project Structure

```
ECOMMERCETASK-MONGODB/
│
├── ecommerce/          # Main app (models, views, serializers)
├── core/               # Database connection (MongoEngine)
├── mysite/             # Django project settings
│
├── .env                # Environment variables
├── .gitignore
├── requirements.txt
├── README.md
├── manage.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/ecommerce-mongodb.git
cd ecommerce-mongodb
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv myenv
myenv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file in root:

```
SECRET_KEY=your-secret-key
DEBUG=True
MONGO_DB_NAME=ecommerce_db
MONGO_URI=mongodb://localhost:27017/ecommerce_db
```

---

### 5️⃣ Start MongoDB

```bash
mongod
```

---

### 6️⃣ Run Server

```bash
python manage.py runserver
```

Server will run at:

```
http://127.0.0.1:8000/
```

---

## 📡 API Endpoints

### 🧾 Products

| Method | Endpoint              | Description        |
| ------ | --------------------- | ------------------ |
| GET    | `/api/products/`      | Get all products   |
| POST   | `/api/products/`      | Create product     |
| GET    | `/api/products/<id>/` | Get single product |
| PUT    | `/api/products/<id>/` | Update product     |
| PATCH  | `/api/products/<id>/` | Partial update     |
| DELETE | `/api/products/<id>/` | Delete product     |

---

### 🛍️ Cart

| Method | Endpoint            | Description      |
| ------ | ------------------- | ---------------- |
| POST   | `/api/cart/add/`    | Add item to cart |
| POST   | `/api/cart/remove/` | Remove item      |
| GET    | `/api/cart/<id>/`   | View cart        |

---

### 💳 Checkout

| Method | Endpoint         | Description |
| ------ | ---------------- | ----------- |
| POST   | `/api/checkout/` | Place order |

---

## 🧪 Testing Flow (Postman)

1. Create Product
2. Get Products
3. Add to Cart
4. View Cart
5. Checkout

---

## ⚠️ Important Notes

* MongoDB uses **ObjectId**, not integer IDs
* Example ID:

  ```
  661f8c9b2a3e4c123abc4567
  ```
* No migrations required (`makemigrations` ❌)
* Data is stored dynamically as documents

---

## 🔥 Key Learnings

* Integrating Django with MongoDB
* Handling ObjectId safely
* Building scalable REST APIs
* Managing NoSQL relationships manually

---

## 👨‍💻 Author

**Karan Khavar**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!

---
