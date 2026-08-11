# Real-Time Product Price Monitoring & Alert System

A Python-based real-time product price monitoring system that stores product prices in MySQL, tracks price history, detects price changes, and sends automated email alerts whenever a product's price changes.

## 🚀 Features

- Fetches product data using Python
- Stores product information in MySQL
- Tracks historical product prices
- Compares current prices with previously recorded prices
- Detects price changes automatically
- Calculates the percentage change in price
- Sends email alerts when a price changes
- Uses SQLAlchemy for database connectivity
- Uses Pandas for handling product data
- Uses Gmail SMTP for email notifications

## 🛠️ Technologies Used

- Python
- Pandas
- MySQL
- SQLAlchemy
- PyMySQL
- SMTP / Gmail
- Git & GitHub

## 📂 Project Structure

```text
project_monitor/
│
├── alert.py       # Price comparison and email alert system
├── db.py          # MySQL database connection
├── fetch.py       # Fetches product data
├── updator.py     # Stores/updates product data
├── main.py        # Main program execution
├── .gitignore     # Protects sensitive files
└── README.md      # Project documentation 