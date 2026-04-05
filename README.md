# 💰 Finance Tracking Backend API

## 📌 Overview

This project is a Python-based Finance Tracking System built using FastAPI.
It allows users to manage financial records such as income and expenses, and provides useful analytics like total income, expenses, and balance.

---

## 🚀 Features

* Create financial transactions (income/expense)
* View all transactions
* Update transactions
* Delete transactions
* Filter transactions (by type, category, date)
* Get financial summary:

  * Total Income
  * Total Expenses
  * Balance

---

## 🛠️ Tech Stack

* Python
* FastAPI
* SQLite
* Uvicorn

---

## 📂 Project Structure

```
finance-backend/
│── app/
│   ├── routes/
│   ├── models/
│   ├── schemas/
│   └── main.py
│── requirements.txt
│── finance.db
│── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Avinash-reddi/finance-backend.git
cd finance-backend
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Server

```bash
uvicorn app.main:app --reload
```

### 4️⃣ Open API Docs

Open in browser:
http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

### 🔹 Transactions

* POST /transactions/ → Create transaction
* GET /transactions/ → Get all transactions
* PUT /transactions/{id} → Update transaction
* DELETE /transactions/{id} → Delete transaction

### 🔹 Analytics

* GET /analytics/summary → Get financial summary

---

## 📊 Example Response

```json
{
  "total_income": 1000,
  "total_expense": 300,
  "balance": 700
}
```

---

## 📌 Assumptions

* Transactions are stored in SQLite database
* Type can be either "income" or "expense"
* Basic validation is handled using FastAPI schemas

---

## 🧠 Conclusion

This project demonstrates backend development skills including API design, data handling, validation, and financial logic implementation.
