Little Lemon - Back-end developer capstone project
Django REST Framework + MySQL

SETUP (macOS, zsh)
1. brew install python git mysql pkg-config
   brew services start mysql
2. python3 -m venv venv
3. source venv/bin/activate
4. pip install -r requirements.txt
5. Create the database in MySQL:  CREATE DATABASE littlelemon;
6. export DB_USER="root"
   export DB_PASSWORD="your_mysql_password"
7. python manage.py migrate
8. python manage.py runserver

TESTS
python manage.py test

API PATHS TO TEST (base URL: http://127.0.0.1:8000)

Static HTML
GET     /
GET     /restaurant/

Registration and authentication
POST    /auth/users/                  body: username, password
POST    /auth/token/login/            body: username, password  -> auth_token
POST    /auth/token/logout/
GET     /auth/users/me/
POST    /restaurant/api-token-auth/   body: username, password  -> token

Menu (GET is public, other methods need a token)
GET     /restaurant/menu/
POST    /restaurant/menu/             body: title, price, inventory
GET     /restaurant/menu/1
PUT     /restaurant/menu/1            body: title, price, inventory
DELETE  /restaurant/menu/1

Table booking (token required)
GET     /restaurant/booking/tables/
POST    /restaurant/booking/tables/   body: name, no_of_guests, booking_date
GET     /restaurant/booking/tables/1/
PUT     /restaurant/booking/tables/1/ body: name, no_of_guests, booking_date
DELETE  /restaurant/booking/tables/1/

INSOMNIA
Add the header:  Authorization: Token <your_token>

Example booking body (JSON):
{"name": "Anna", "no_of_guests": 2, "booking_date": "2027-01-15T19:00:00Z"}
