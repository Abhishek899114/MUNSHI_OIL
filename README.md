# Munshi Oil – Backend Only (Django + DRF + SQLite)

This ZIP contains **only the backend**. Your existing HTML/CSS/JavaScript frontend is not included or modified. Connect your frontend to the API endpoints below.

## 1. Open backend in VS Code
Extract this ZIP. In VS Code choose **File → Open Folder** and open `munshi_oil_backend_only`.

Open the integrated terminal in this folder and run:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py manage.py makemigrations store
py manage.py migrate
py manage.py seed_products
py manage.py createsuperuser
py manage.py runserver
```

If PowerShell blocks activation:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Backend runs at `http://127.0.0.1:8000/`.
Admin panel: `http://127.0.0.1:8000/admin/`.

## 2. Connect your separately opened frontend
For VS Code Live Server, this backend allows local origins on ports 5500 and 5501.
Use the full backend URL in JavaScript, not relative paths:

```js
const API_BASE = "http://127.0.0.1:8000";

async function getCsrfToken() {
  const response = await fetch(`${API_BASE}/api/csrf/`, {
    credentials: "include"
  });
  const data = await response.json();
  return data.csrfToken;
}

async function postApi(path, payload, csrfToken) {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      "X-CSRFToken": csrfToken
    },
    body: JSON.stringify(payload)
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(JSON.stringify(data));
  return data;
}
```

Important:
- Open the frontend using `http://127.0.0.1:5500` or `http://localhost:5500` (or port 5501).
- Keep hostnames consistent: if frontend uses `127.0.0.1`, use `127.0.0.1` for API too.
- Do not open the HTML directly as `file://`; use VS Code Live Server.
- For production, set exact deployed frontend origin in `CORS_ALLOWED_ORIGINS` and `CSRF_TRUSTED_ORIGINS`, use HTTPS, and configure secure cookies. Never use wildcard CORS with credentials.

## 3. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/csrf/` | CSRF cookie/token |
| POST | `/api/auth/signup/` | Customer registration |
| POST | `/api/auth/login/` | Customer login |
| POST | `/api/auth/logout/` | Logout |
| GET | `/api/auth/me/` | Current customer login status |
| GET | `/api/products/` | Available products |
| POST | `/api/orders/` | Create an order request |
| GET | `/api/orders/mine/` | Logged-in customer's order history |
| POST | `/api/enquiries/` | Save contact enquiry |
| GET | `/api/admin/dashboard/` | Staff-only dashboard summary |

### Signup JSON
```json
{
  "username": "customer01",
  "first_name": "Aman",
  "last_name": "Kumar",
  "email": "aman@example.com",
  "phone": "9876543210",
  "password": "Use-A-Strong-Password-123!"
}
```

### Order JSON
```json
{
  "product": 1,
  "customer_name": "Aman Kumar",
  "phone": "9876543210",
  "email": "aman@example.com",
  "quantity": 2,
  "delivery_address": "Full delivery address, city, PIN",
  "notes": "Please call before delivery"
}
```

### Enquiry JSON
```json
{
  "name": "Aman",
  "contact": "9876543210",
  "message": "I want to know about bulk order pricing."
}
```

## 4. Admin
Create a superuser with `py manage.py createsuperuser`, then log in at `/admin/`.
From there manage Products, Orders, Enquiries and Customer Profiles. The admin dashboard API is protected and requires a staff login.

## 5. Notifications
Development uses Django's console email backend. New order/enquiry notification content appears in the terminal running Django. Configure SMTP values in `.env` to send real emails; never commit `.env`.

## 6. Security / production
- Replace the development SECRET_KEY.
- Set `DEBUG=False` and real `ALLOWED_HOSTS`.
- Use HTTPS and secure session/CSRF cookies.
- Set exact production CORS/CSRF trusted origins.
- Back up SQLite; PostgreSQL migration can be done later.
- This project accepts order requests; it does not process online payments.
