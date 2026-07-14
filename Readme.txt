Little Lemon Restaurant — Backend API
======================================

API Paths for Peer Review Testing
-----------------------------------

Authentication:
  POST   /auth/users/              Register a new user
                                   Body: {"username": "...", "password": "..."}

  POST   /auth/token/login/        Obtain an auth token
                                   Body: {"username": "...", "password": "..."}
                                   Returns: {"auth_token": "..."}

  POST   /auth/token/logout/       Revoke the current token
                                   Header: Authorization: Token <auth_token>

Menu API (GET is public; POST/PUT/DELETE require auth token):
  GET    /api/menu-items/          List all menu items
  POST   /api/menu-items/          Create a menu item
                                   Body: {"title": "...", "price": "9.99", "inventory": 10}
  GET    /api/menu-items/{id}/     Retrieve a single menu item
  PUT    /api/menu-items/{id}/     Update a menu item
  DELETE /api/menu-items/{id}/     Delete a menu item

Booking API (all operations require auth token):
  GET    /api/bookings/            List all bookings
  POST   /api/bookings/            Create a booking
                                   Body: {"name": "...", "no_of_guests": 2, "booking_date": "2026-08-01T19:00:00Z"}
  GET    /api/bookings/{id}/       Retrieve a single booking
  PUT    /api/bookings/{id}/       Update a booking
  DELETE /api/bookings/{id}/       Delete a booking

Admin:
  GET    /admin/                   Django admin panel

Home page (static HTML):
  GET    /                         Welcome page

-----
How to test with Insomnia:
1. POST to /auth/users/ to register.
2. POST to /auth/token/login/ to get your token.
3. In subsequent requests, add Header: Authorization: Token <your_token>
