# 🍽️ Khanate Restaurant Management System

A comprehensive, terminal-based **Restaurant Management System** built in pure Python. Designed for **Khanate Restaurant**, this CLI application streamlines daily hospitality operations—including multi-floor staff & payroll management, digital menu administration, customer review handling, facility issue tracking, financial monitoring, and debt management.

---

## ✨ Key Features

### 1. 👥 Employees & Payroll Management (`Employees`)
* **Multi-Department Directory:** Pre-configured organizational structure covering **1st Floor**, **2nd Floor**, **3rd Floor**, **Media**, **Management**, and **Basement (Kitchen & Stewarding)** roles.
* **Full CRUD Operations:** View formatted employee rosters with salaries, hire new staff with auto-incrementing IDs, edit existing records (preserving unchanged fields), and process terminations with confirmation prompts.

### 2. 🍲 Digital Menu Management (`Meals`)
* **Categorized Menu:** Supports structured dish categories (*Seafood / Дары моря*, *Pasta / Паста*, *Steaks & Grill / Стейк*) with formatted pricing in UZS.
* **Dynamic Menu Control:** Add new dishes with automatic unique key generation, update dish names or prices, and remove discontinued items safely.

### 3. ⭐ Customer Reviews & Reputation (`ReviewList`)
* **Formatted Feedback Feed:** Displays customer ratings (1–5 stars), dates, wrapped review text, and anonymous author handling.
* **Management Replies:** Respond directly to customer feedback, overwrite existing replies with confirmation, and filter answered reviews.

### 4. 🔧 Operational Weaknesses Tracker (`Weaknesses`)
* **Issue Logging:** Tracks facility, staffing, and service bottlenecks (e.g., kitchen ventilation, seating repairs, Wi-Fi coverage) while preventing duplicate entries.
* **Resolution Audit Trail:** Mark individual or all issues as resolved with mandatory resolution notes, automatically archiving them into a **Solved History** log.

### 5. 📊 Financial Monitoring (`Monitoring`)
* **Period-Based Income Tracking:** Record revenue by **day**, **week**, **month**, or **year** with leap-year calendar validation and automatic daily average income calculations.
* **Expense & Overdraft Control:** Log operational expenses with real-time balance checks to prevent negative balances.
* **Financial Summary:** View current balance, total income, total expenses, net profit, and itemized transaction histories.

### 6. 💳 Debt & Liability Ledger (`Debts`)
* **Validated Debt Recording:** Log liabilities for the current date or historical dates (with strict calendar and future-date validation).
* **Flexible Repayment:** Clear all debts, pay off individual debts in full, or record partial payments with automatic percentage-paid and remaining-balance calculations.

---

## 🏗️ Project Architecture

```text
Khanate-Restaurant-Management/
│
├── Khanate_Restaurant_Management.py   # Main application entry point & core classes
├── README.md                          # Project documentation
└── LICENSE                            # MIT Licensem
