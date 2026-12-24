# Inventory Management REST API

A Django REST Framework API for managing products, suppliers, customers, and inventory transactions.

## Overview

This project provides HTTP endpoints for maintaining product records and recording purchases. It helps keep product information and stock quantities in one place, while purchase transactions automatically increase inventory.

The current database configuration uses SQLite. The API is organized into Django apps for products and related records, purchases, sales, notes, and accounts.

## Features

- Create, list, retrieve, update, and delete products.
- Create and browse purchase transactions, including retrieving a transaction by ID.
- Return purchase records in newest-first order.
- Increase product stock automatically when a purchase is created.
- Keep purchase creation and its stock update within one database transaction.
- Manage supplier and customer records through their registered API resources.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (configured in `config/settings.py`)

## Project Structure

```text
.
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── config/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── master/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   └── views.py
├── notes/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   └── views.py
├── purchasing/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   └── views.py
├── sales/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   └── views.py
├── db.sqlite3
├── manage.py
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/RadhityaAlhafizz/InvenTrack.git
cd InvenTrack
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

There is currently no dependency manifest in the repository. Install the framework packages directly:

```bash
python -m pip install Django djangorestframework
```

### 4. Configure the application

The current settings do not read environment variables. SQLite is configured in `config/settings.py`, and no additional setup is required for local development.

The checked-in settings contain a development-only secret key and have `DEBUG` enabled. Review and replace these settings before deploying the application.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/`.

## API Endpoints

All endpoints below are prefixed with `/api/` and use trailing slashes.

### Products

| HTTP Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/products/` | List products (ordered by name). |
| `POST` | `/api/products/` | Create a product. |
| `GET` | `/api/products/{id}/` | Retrieve a product. |
| `PUT` | `/api/products/{id}/` | Replace a product's editable fields. |
| `PATCH` | `/api/products/{id}/` | Partially update a product. |
| `DELETE` | `/api/products/{id}/` | Delete a product. Deletion is restricted when it is referenced by a purchase or sale. |

Product fields are `sku`, `name`, `price`, and `stock`. The `stock` field is read-only through the product API; stock changes through purchase and sale transactions.

### Purchases

| HTTP Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/purchases/` | List purchases, newest first. |
| `POST` | `/api/purchases/` | Create a purchase and increase the related product's stock. |
| `GET` | `/api/purchases/{id}/` | Retrieve a purchase. |

Purchase creation requires existing supplier and product records. A supplier resource is available at `/api/suppliers/`; the `supplier` and `product` request fields use their record IDs. Purchase quantity must be at least `1`.

## Example Request & Response

### Create a product

```http
POST /api/products/
Content-Type: application/json
```

```json
{
  "sku": "KB-MECH-001",
  "name": "Mechanical Keyboard",
  "price": 850000
}
```

Example response:

```json
{
  "id": 1,
  "sku": "KB-MECH-001",
  "name": "Mechanical Keyboard",
  "price": 850000,
  "stock": 0
}
```

Stock is initialized to `0` and cannot be set through this endpoint.

### Create a purchase

Assuming supplier `2` and product `1` already exist:

```http
POST /api/purchases/
Content-Type: application/json
```

```json
{
  "supplier": 2,
  "product": 1,
  "quantity": 5
}
```

Example response:

```json
{
  "id": 1,
  "supplier": 2,
  "product": 1,
  "quantity": 5,
  "created_at": "2026-12-17T01:00:00Z"
}
```

After this purchase succeeds, the product's stock increases by `5`. For example, stock changes from `0` to `5`. The returned `created_at` value is generated when the transaction is created.

## Database Transaction

Purchase creation runs inside Django's `transaction.atomic` block. The purchase record and stock update therefore commit together; if an error occurs during creation, the database transaction is rolled back.

The stock update uses `F("stock") + quantity`. This tells the database to increment the current stock value directly, rather than calculating a new value from a potentially stale value loaded into Python.

## Future Improvements

- Add a dependency manifest with pinned, tested package versions.
- Add API authentication and permission rules if the deployment requires them.
- Add pagination and filtering for larger product and transaction lists.
- Add automated API tests for purchase validation and stock updates.
- Move secrets and deployment-specific settings to environment variables.
- Provide API schema documentation, such as an OpenAPI specification.

## Author

- **Name:** [Author Name]
- **GitHub:** [GitHub Profile](https://github.com/your-username)
