QuickKart - Django REST API (Assessment)
=======================================

This is a minimal Django + Django REST Framework project implementing:
- DeliveryOrder model (create, update, delete, list, tracking)
- DeliveryAgent model (add, update, delete, list, assign to order)
- Endpoints with JSON responses using DRF ViewSets and Routers.

How to run (locally)
--------------------
1. Create and activate a virtualenv
2. Install requirements: pip install -r requirements.txt
3. Run migrations: python manage.py migrate
4. Create a superuser (for admin): python manage.py createsuperuser
5. Run server: python manage.py runserver
6. API root: http://127.0.0.1:8000/api/

Key endpoints
- /api/orders/      (list, create, retrieve, update, delete)
- /api/orders/{id}/update_status/  (PATCH to change status)
- /api/orders/by_tracking/?code=T123 (GET)
- /api/agents/      (list, create, retrieve, update, delete)
- /api/agents/{id}/assign/ (POST with {'order_id': <id>})

Notes
- This scaffold is for development & assessment. SECRET_KEY and DEBUG should be set properly for production.
