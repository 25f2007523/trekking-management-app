# Trekking Management System

A web-based Trekking Management System developed using Flask and SQLite as part of the IIT Madras BS Degree – App Development I project.

## Features

- Role-based authentication (Admin, Staff, User)
- User and Staff registration
- Admin dashboard
- Trek management (Add, Edit, Delete)
- Staff approval and trek assignment
- Trek booking and cancellation
- Booking history
- User blacklisting and unblacklisting
- View all bookings
- Duplicate booking prevention
- Automatic slot management

## Technologies Used

- Python
- Flask
- SQLite
- Jinja2
- HTML
- CSS

## Project Structure

```
.
├── app.py
├── auth.py
├── database.py
├── admin.py
├── staff.py
├── user.py
├── templates/
├── requirements.txt
└── trekking.db
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
cd Trekking-Management-System
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```

The application will start on:

```
http://127.0.0.1:5000
```

## Default Admin Credentials

```
Email: admin@gotrek.com
Password: admin@123
```

## License

This project was developed for educational purposes as part of the IIT Madras BS Degree program.
