# 🧪 Selenium Test Suite

> Automated testing for KLE Hostel Management System

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green?logo=selenium&logoColor=white)
![Chrome](https://img.shields.io/badge/Chrome-Latest-yellow?logo=googlechrome&logoColor=white)

---

## 📋 Table of Contents

- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Running Tests](#-running-tests)
- [Test Cases](#-test-cases)
- [Configuration](#%EF%B8%8F-configuration)
- [Troubleshooting](#-troubleshooting)

---

## � Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.10 or higher |
| Google Chrome | Latest |
| ChromeDriver | Matching Chrome version |

> 💡 **Tip:** Download ChromeDriver from [chromedriver.chromium.org](https://chromedriver.chromium.org/downloads)

---

## � Installation

### Step 1: Open Command Prompt

Navigate to the Selenium folder:

```cmd
cd path\to\Selenium
```

### Step 2: Create Virtual Environment

```cmd
python -m venv venv
```

### Step 3: Activate Virtual Environment

```cmd
venv\Scripts\activate
```

You should see `(venv)` prefix in your command prompt.

### Step 4: Install Selenium

```cmd
pip install selenium
```

---

## 🚀 Running Tests

### ⚠️ Before Running Tests

Make sure the application is running:

**Terminal 1 - Backend:**
```cmd
cd SEback
npm run dev
```

**Terminal 2 - Frontend:**
```cmd
cd SEprojectfinal
npm run dev
```

Application URL: `http://localhost:5173`

### Run a Single Test

```cmd
python TC_AUTH_01.py
```

### Run All Tests

```cmd
python TC_AUTH_01.py
python TC_AUTH_02.py
python TC_AUTH_03.py
python TC_AUTH_04.py
python TC_RPT_01.py
python TC_RPT_02.py
python TC_RPT_03.py
python TC_RPT_04.py
```

---

## � Test Cases

### 🔐 Authentication Tests

| ID | Test Name | Expected Result |
|----|-----------|-----------------|
| `TC_AUTH_01` | Student Login (Valid) | ✅ Login successful → Dashboard |
| `TC_AUTH_02` | Admin Login (Valid) | ✅ Login successful → Admin Dashboard |
| `TC_AUTH_03` | Student Login (Invalid Password) | ❌ Error: "Room credentials invalid" |
| `TC_AUTH_04` | Role-Based Access Control | ❌ Student credentials rejected on Admin portal |

### 📋 Report Submission Tests

| ID | Test Name | Expected Result |
|----|-----------|-----------------|
| `TC_RPT_01` | Submit Report (All Fields) | ✅ Report submitted successfully |
| `TC_RPT_02` | Submit Without Cleaning Type | ❌ Validation error shown |
| `TC_RPT_03` | Submit Without Optional Fields | ✅ Report submitted successfully |
| `TC_RPT_04` | Admin Log Data Verification | ✅ Data matches student submission |

---

## ⚙️ Configuration

### Test Credentials

| User | Room/Username | Password |
|------|---------------|----------|
| Student 1 | `101A` | `room101A` |
| Student 2 | `102A` | `room102A` |
| Admin | `admin` | `admin@123` |

### Modify Settings

Edit variables at the top of each test file:

```python
URL = "http://localhost:5173"
DELAY = 4  # seconds between actions
```

---

## 🐛 Troubleshooting

<details>
<summary><b>ChromeDriver Version Mismatch</b></summary>

Download ChromeDriver matching your Chrome version:
1. Check Chrome version: `chrome://settings/help`
2. Download matching ChromeDriver from [chromedriver.chromium.org](https://chromedriver.chromium.org/downloads)
3. Add to PATH or place in project folder

</details>

<details>
<summary><b>Element Not Found Error</b></summary>

Increase the delay between actions:
```python
DELAY = 6  # increase from 4 to 6
```

</details>

<details>
<summary><b>Invalid Session ID</b></summary>

Browser was closed unexpectedly. Simply run the test again.

</details>

---

## 📊 Sample Output

```
=== TC_AUTH_01: Student Login Test ===

[1] Opening main page...
[2] Clicking 'Login to Portal' button...
[3] Selecting Student Portal...
[4] Entering room number: 101A
[5] Entering password...
[6] Clicking Sign In...
[7] Waiting for login response...

✅ TEST PASSED
   - URL: http://localhost:5173/student/dashboard
   - Login Successful!

Browser closed.

Final Result: PASS
```

---

<p align="center">
  Made for KLE Tech Hostel Management System
</p>
