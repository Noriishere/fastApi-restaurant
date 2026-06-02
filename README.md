# Progress Project Restaurant API

## Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Pydantic
* JWT (akan dibuat nanti)

---

## Arsitektur Folder

app/
├── api/
├── core/
├── database/
│   ├── **init**.py
│   ├── base.py
│   ├── session.py
│   └── dependencies.py
├── models/
├── schemas/
├── repositories/
├── services/
├── enums/
├── utils/
└── main.py

---

## Database Convention

* Semua primary key menggunakan UUID
* PostgreSQL menggunakan extension pgcrypto
* UUID dibuat dengan:

server_default=text("gen_random_uuid()")

* Semua foreign key mengikuti UUID
* Tidak menggunakan FK ke name atau email
* Semua relasi mengarah ke id

---

## Money Fields

Gunakan:

Numeric(12, 2)

Jangan gunakan Float.

Digunakan pada:

* menu_items.price
* orders.total_amount
* payments.amount
* order_items.unit_price
* order_items.subtotal

---

## Tabel yang Sudah Disepakati

### users

* id (UUID)
* name
* email
* password_hash
* role
* created_at
* updated_at

Role:

* customer
* cashier
* admin

---

### categories

* id (UUID)
* name
* created_at

---

### menu_items

* id (UUID)
* category_id
* name
* description
* price
* image_url
* is_available
* created_at

---

### tables

* id (UUID)
* table_number
* capacity
* status
* created_at

Status:

* available
* occupied
* reserved

---

### orders

* id (UUID)
* table_id
* customer_name
* status
* total_amount
* created_by (users.id)
* created_at
* updated_at

Status:

* pending
* preparing
* served
* completed
* cancelled

---

### order_items

* id (UUID)
* order_id
* menu_item_id
* quantity
* unit_price
* subtotal
* notes
* created_at

---

### payments

* id (UUID)
* order_id
* method
* amount
* status
* paid_at
* created_at

Method:

* cash
* qris
* debit
* credit_card

Status:

* pending
* paid
* failed
* refunded

---

## Backend Layer

API
↓
Service
↓
Repository
↓
PostgreSQL

---

## Catatan Penting

* Pakai Alembic untuk migration
* Jangan pakai Base.metadata.create_all()
* Import semua model ke Alembic sebelum autogenerate
* database/**init**.py digunakan sebagai public export agar import lebih singkat

Contoh:

from app.database import Base
from app.database import get_db
from app.database import SessionLocal
