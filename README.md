# Movie Booking System (CLI)

A robust, modular Command Line Interface (CLI) application for managing movie ticket bookings. This project demonstrates backend development principles, secure user authentication, and efficient database management.

## 🚀 Key Features

- **Secure Authentication:** Implements industry-standard password hashing using `bcrypt` to protect user credentials.
- **Environment Configuration:** Uses `.env` files to securely manage database credentials, keeping sensitive information out of the source code.
- **Robust Database Management:** Features a custom `contextmanager` for MySQL connections, ensuring that database cursors and connections are always properly closed, preventing memory leaks and connection errors.
- **Interactive CLI Menu:** A user-friendly menu system for booking seats, canceling tickets, and viewing showtimes.
- **Data Validation:** Includes validation for emails, phone numbers, and passwords to ensure data integrity.
- **CAPTCHA Verification:** Adds an extra layer of security during login and signup to prevent automated attacks.

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Database:** MySQL
- **Libraries:**
  - `mysql-connector-python`: For database interaction.
  - `bcrypt`: For secure password hashing.
  - `python-dotenv`: For managing environment variables.

## 📂 Project Structure

```text
movie-booking/
├── auth/               # Authentication logic (Login, Signup, CAPTCHA)
├── booking/            # Core business logic (Movies, Seats, Cancellations)
├── db/                 # Database connection and context management
├── .env                # Sensitive configuration (Host, User, Password)
├── main.py             # Application entry point
└── menu.py             # Main navigation menu
```

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd movie-booking
   ```

2. **Install Dependencies:**
   ```bash
   pip install mysql-connector-python bcrypt python-dotenv
   ```

3. **Configure Database:**
   - Create a MySQL database named `tickets`.
   - Create the required tables (`users`, `movie`, `seats`).
   - Update the `.env` file with your local MySQL credentials:
     ```env
     DB_HOST=localhost
     DB_USER=your_username
     DB_PASSWORD=your_password
     DB_NAME=tickets
     ```

4. **Run the Application:**
   ```bash
   python main.py
   ```

## 🗄️ Database Schema

To set up the project, create a MySQL database named `tickets` and run the following queries:

```sql
CREATE TABLE users (
    email VARCHAR(100),
    username VARCHAR(50) PRIMARY KEY,
    phone VARCHAR(15),
    city VARCHAR(50),
    state VARCHAR(50),
    password VARCHAR(255)
);

CREATE TABLE movie (
    movie_id INT PRIMARY KEY,
    movie VARCHAR(100),
    city VARCHAR(50),
    slot_1 VARCHAR(20),
    slot_2 VARCHAR(20),
    slot_3 VARCHAR(20),
    slot_4 VARCHAR(20)
);

CREATE TABLE seats (
    movie_id INT,
    timing VARCHAR(20),
    available_seats INT,
    front_seats INT,
    middle_seats INT,
    back_seats INT,
    FOREIGN KEY (movie_id) REFERENCES movie(movie_id)
);

CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    movie_id INT,
    show_time VARCHAR(20),
    seat_type VARCHAR(20),
    num_seats INT,
    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (username) REFERENCES users(username),
    FOREIGN KEY (movie_id) REFERENCES movie(movie_id)
);
```

## 🛡️ Security Highlights

In a recent refactor, the project was upgraded from plain-text storage to **Bcrypt hashing**. This ensures that even if the database is compromised, user passwords remain unreadable. Additionally, the move to a **Context Manager** for database operations ensures atomic-like behavior for commits and rollbacks, significantly improving the application's reliability.
