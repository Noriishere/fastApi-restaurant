# 🍽️ NorRestaurant API

API RESTful yang modern dan efisien untuk mengelola seluruh operasional restoran **NorRestaurant** (Kategori, Menu, Meja, Pesanan, Pembayaran, Autentikasi JWT, Pengguna, dan Dashboard Analytics). Dibangun menggunakan **FastAPI**, **SQLAlchemy**, **MySQL**, dan siap dijalankan dengan **Docker**.

---

## 🛠️ Tech Stack

* **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12)
* **Database**: MySQL 8.0
* **ORM**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/)
* **Database Driver**: PyMySQL
* **Database Migration**: [Alembic](https://alembic.sqlalchemy.org/)
* **Authentication**: JWT (JSON Web Tokens) & Bcrypt
* **Data Validation**: [Pydantic v2](https://docs.pydantic.dev/)
* **Containerization**: Docker & Docker Compose
* **CI/CD**: GitHub Actions

---

## 🏗️ Architecture & Folder Structure

Proyek ini menerapkan pola arsitektur **Repository-Service Pattern** berlapis:

```text
Client ──► FastAPI Router (API Layer) ──► Service Layer ──► Repository Layer ──► SQLAlchemy ORM ──► MySQL
```

```text
fastApi-restaurant/
├── .github/workflows/      # CI/CD GitHub Actions Pipeline
├── alembic/                # Migration scripts & configuration
│   └── versions/           # Migration revision files
├── app/
│   ├── api/                # API Routers & Auth Dependencies
│   ├── config/             # Environment configuration (Pydantic Settings)
│   ├── database/           # DB session, engine, & base class
│   ├── models/             # SQLAlchemy ORM Models
│   ├── repositories/       # Data Access Layer (Database Query)
│   ├── schemas/            # Pydantic Schemas (Request/Response validation)
│   ├── services/           # Business Logic Layer
│   └── utils/              # Security & Hashing Utilities
├── docs/                   # Documentation files (PRD, Architecture, Database, etc.)
├── .env                    # Environment configuration
├── .dockerignore           # Docker build ignore rules
├── docker-compose.yml      # Docker Compose definition (App + MySQL)
├── Dockerfile              # Container build instructions
├── main.py                 # Application entry point
└── requirements.txt        # Python dependencies
```

---

## 🚀 Quick Start (Menjalankan Aplikasi)

### Opsi 1: Menjalankan dengan Docker (Rekomendasi) 🐳

Pastikan [Docker](https://www.docker.com/) dan [Docker Compose](https://docs.docker.com/compose/) sudah terinstall di komputer Anda.

1. **Clone repositori**:
   ```bash
   git clone https://github.com/Noriishere/fastApi-restaurant.git
   cd fastApi-restaurant
   ```

2. **Jalankan dengan Docker Compose**:
   ```bash
   docker compose up --build -d
   ```
   *Perintah ini secara otomatis akan:*
   - Menjalankan container MySQL (`norrestaurant_db`).
   - Menunggu database *healthy*.
   - Menjalankan migrasi database via Alembic (`alembic upgrade head`).
   - Menjalankan server FastAPI (`norrestaurant_api`) di `http://localhost:8000`.

3. **Cek Log Container**:
   ```bash
   docker compose logs -f app
   ```

4. **Menghentikan Container**:
   ```bash
   docker compose down
   ```

---

### Opsi 2: Menjalankan Lokal (Tanpa Docker) 💻

1. **Persyaratan**:
   - Python 3.12+
   - MySQL Server 8.0+

2. **Buat Virtual Environment & Install Dependencies**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/macOS
   # venv\Scripts\activate   # Windows
   
   pip install -r requirements.txt
   ```

3. **Konfigurasi Environment (`.env`)**:
   Buat file `.env` di root direktori:
   ```env
   APP_NAME=NorRestaurant
   APP_ENV=development

   DB_HOST=localhost
   DB_PORT=3306
   DB_USERNAME=root
   DB_PASSWORD=your_mysql_password
   DB_DATABASE=norrestaurant_db

   SECRET_KEY=super-secret-key-norrestaurant-api-change-me
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=1440
   ```

4. **Jalankan Database Migration**:
   ```bash
   alembic upgrade head
   ```

5. **Jalankan Server Development**:
   ```bash
   uvicorn main:app --reload
   ```

---

## 📖 Dokumentasi API Interactive

Setelah server berjalan, Anda dapat mengakses dokumentasi interaktif bawaan FastAPI di browser:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 📌 Endpoint API (`/api/v1`)

### 🔐 Autentikasi (`/api/v1/auth`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `POST` | `/auth/register` | Mendaftar akun pengguna baru | Public |
| `POST` | `/auth/login` | Login dan mendapatkan JWT Access Token | Public |
| `GET` | `/auth/me` | Mengambil profile pengguna yang sedang login | Bearer Token |

### 👤 Pengguna / Users (`/api/v1/users`) *(Admin Only)*
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/users/` | Mengambil daftar seluruh pengguna | Admin |
| `GET` | `/users/{id}` | Mengambil detail pengguna berdasarkan ID | Admin |
| `POST` | `/users/` | Membuat data pengguna baru | Admin |
| `PUT` | `/users/{id}` | Memperbarui data pengguna | Admin |
| `DELETE` | `/users/{id}` | Menghapus data pengguna | Admin |

### 📂 Kategori (`/api/v1/categories`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/categories/` | Mengambil daftar semua kategori | Public |
| `GET` | `/categories/{id}` | Mengambil detail kategori berdasarkan ID | Public |
| `POST` | `/categories/` | Membuat kategori baru | Admin / Cashier |
| `PUT` | `/categories/{id}` | Memperbarui data kategori | Admin / Cashier |
| `DELETE` | `/categories/{id}` | Menghapus kategori | Admin |

### 🍕 Menu Item (`/api/v1/menu-items`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/menu-items/` | Mengambil daftar seluruh menu | Public |
| `GET` | `/menu-items/available` | Mengambil daftar menu yang tersedia (`is_available = true`) | Public |
| `GET` | `/menu-items/category/{category_id}` | Mengambil daftar menu berdasarkan ID kategori | Public |
| `GET` | `/menu-items/{id}` | Mengambil detail menu berdasarkan ID | Public |
| `POST` | `/menu-items/` | Membuat menu baru | Admin |
| `PUT` | `/menu-items/{id}` | Memperbarui data menu | Admin |
| `DELETE` | `/menu-items/{id}` | Menghapus menu | Admin |

### 🪑 Meja / Table (`/api/v1/tables`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/tables/` | Mengambil daftar seluruh meja | Public |
| `GET` | `/tables/available` | Mengambil daftar meja yang statusnya `available` | Public |
| `GET` | `/tables/{id}` | Mengambil detail meja berdasarkan ID | Public |
| `POST` | `/tables/` | Membuat data meja baru | Admin |
| `PUT` | `/tables/{id}` | Memperbarui status / kapasitas meja | Admin / Cashier |
| `DELETE` | `/tables/{id}` | Menghapus data meja | Admin |

### 📝 Order (`/api/v1/orders`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/orders/` | Mengambil daftar seluruh pesanan | Admin / Cashier |
| `GET` | `/orders/{id}` | Mengambil detail pesanan berdasarkan ID | Admin / Cashier |
| `POST` | `/orders/` | Membuat pesanan baru | Admin / Cashier |
| `PUT` | `/orders/{id}` | Memperbarui data / status pesanan | Admin / Cashier |
| `DELETE` | `/orders/{id}` | Menghapus data pesanan | Admin |

### 💳 Pembayaran / Payment (`/api/v1/payments`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/payments/` | Mengambil daftar seluruh pembayaran | Admin / Cashier |
| `GET` | `/payments/{id}` | Mengambil detail pembayaran berdasarkan ID | Admin / Cashier |
| `GET` | `/payments/order/{order_id}` | Mengambil data pembayaran berdasarkan ID Pesanan | Admin / Cashier |
| `POST` | `/payments/` | Melakukan pembayaran pesanan (Otomatis mengubah status Order ke `completed`) | Admin / Cashier |
| `PUT` | `/payments/{id}` | Memperbarui data pembayaran | Admin |
| `DELETE` | `/payments/{id}` | Menghapus data pembayaran | Admin |

### 📊 Dashboard & Reporting (`/api/v1/dashboard`)
| Method | Endpoint | Deskripsi | Authorization |
|--------|----------|-----------|---------------|
| `GET` | `/dashboard/summary` | Ringkasan statistik (total omzet, jumlah order, status meja, dll) | Admin / Cashier |
| `GET` | `/dashboard/sales-report` | Laporan penjualan harian (dengan filter `start_date` & `end_date`) | Admin / Cashier |
| `GET` | `/dashboard/top-items` | Menu makanan/minuman terlaris | Admin / Cashier |

---

## 🗄️ Skema Database

Semua Primary Key menggunakan **UUID** (`VARCHAR(36)`).

* **`users`**: Customer, Cashier, Admin (password di-hash dengan Bcrypt).
* **`categories`**: Kategori menu (misal: Makanan, Minuman, Dessert).
* **`menu_items`**: Data item makanan/minuman, harga (`DECIMAL(12,2)`), status ketersediaan.
* **`tables`**: Nomor meja, kapasitas, status (`available`, `occupied`, `reserved`).
* **`orders`**: Header pesanan, relasi ke meja & pelanggan, status (`pending`, `preparing`, `served`, `completed`, `cancelled`).
* **`order_items`**: Detail item yang dipesan, harga satuan, subtotal.
* **`payments`**: Metode pembayaran (`cash`, `qris`, `debit`, `credit_card`), status pembayaran (`pending`, `paid`, `failed`, `refunded`).

---

## ⚙️ Perintah Migration (Alembic)

- **Membuat Migration Baru**:
  ```bash
  alembic revision --autogenerate -m "pesan_migration"
  ```
- **Menjalankan Migration (Up)**:
  ```bash
  alembic upgrade head
  ```
- **Pembatalan Migration (Rollback / Down)**:
  ```bash
  alembic downgrade -1
  ```

---

## 📝 Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE).
