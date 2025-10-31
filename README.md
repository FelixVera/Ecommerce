# Django E-Commerce

This is an e-commerce project developed with Django, which includes shopping cart functionality, product management, orders, and simulated payments.
---

## 🛠 Technologies used

- **Python 3.12**
- **Django 4.x**
- **SQLite** 
- HTML, CSS 
- Libraries: `django`,

---

## 📦 Features

1. **Product Management**
   - Product Listing
   - Product Details
   - Optional Image and Stock

2. **Shopping Cart**
   - Add, remove and empty products
   - Saved in user session


3. **Orders**
   - Create orders from the shopping cart
   - Record products, quantity, and price in the order
   - Empty the shopping cart upon order confirmation

4. **Simulated payments**
   - Payment confirmation
   - Mark the order as paid
   - Confirmation templates

5. **Type hints y buenas prácticas**
   - All views and methods typed with `HttpRequest`, `HttpResponse`, `Product`.
   - Classes for strollers with clear methods (`add`, `remove`, `clear`, `__iter__`, `get_total_price`)

---

## 🚀 Installation

1. Clone the repository:

```bash
git clone https://github.com/tu_usuario/django-ecommerce.git
cd django-ecommerce
