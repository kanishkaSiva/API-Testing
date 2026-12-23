# Banking Application – REST API Development & Testing

## 📌 Project Overview

This project is a Python-based Banking Application developed using Flask REST APIs and the Requests library.

The application provides banking functionalities such as customer authentication, account balance enquiry, beneficiary management, money transfers, transaction history, and beneficiary deletion.

It also includes separate Python scripts to perform API testing by sending GET, POST, and DELETE requests and validating API responses.

## 🎯 Objectives

- Develop REST APIs using Python Flask.
- Implement basic token-based authentication.
- Perform banking operations through API endpoints.
- Test GET, POST, and DELETE HTTP methods.
- Validate API response status codes and JSON data.
- Understand API request and response handling.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | REST API development |
| Requests | API testing |
| JSON | Data exchange |
| HTTP | API communication |

## 📂 Project Structure

```text
Banking-API-Project/
│
├── bankapp.py
│   └── Flask banking application and API endpoints
│
├── BasicMethods(1).py
│   └── Basic GET and POST API examples
│
├── Get.py
│   └── Account balance API testing
│
├── Post.py
│   └── Add beneficiary API testing
│
├── Delete.py
│   └── Delete beneficiary API testing
│
└── README.md
```

## 🚀 Application Features

### 1. Customer Login API

- Accepts username and password.
- Validates customer credentials.
- Generates a demo authentication token.
- Returns HTTP 200 for successful login.
- Returns HTTP 401 for invalid credentials.

**Endpoint:**

`POST /api/login`

### 2. Account Balance API

- Retrieves customer account balance.
- Validates authentication token.
- Checks account ID.
- Returns account balance in INR.

**Endpoint:**

`GET /api/accounts/101/balance`

### 3. Add Beneficiary API

- Adds a new beneficiary.
- Accepts beneficiary name and account number.
- Validates required information.
- Returns the newly created beneficiary.

**Endpoint:**

`POST /api/beneficiaries`

### 4. View Beneficiaries API

- Retrieves the list of registered beneficiaries.
- Requires authentication.
- Returns beneficiary details in JSON format.

**Endpoint:**

`GET /api/beneficiaries`

### 5. Money Transfer API

- Transfers money to an existing beneficiary.
- Validates beneficiary ID.
- Checks transfer amount.
- Verifies sufficient account balance.
- Updates the account balance.
- Records successful transactions.

**Endpoint:**

`POST /api/transfers`

### 6. Transaction History API

- Retrieves previous transactions.
- Displays transaction ID, beneficiary ID, amount, and status.

**Endpoint:**

`GET /api/transactions`

### 7. Delete Beneficiary API

- Deletes an existing beneficiary.
- Checks whether the beneficiary exists.
- Returns a success or failure response.

**Endpoint:**

`DELETE /api/beneficiaries/<beneficiary_id>`

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd Banking-API-Project
```

### Step 3: Install Required Libraries

```bash
pip install flask requests
```

### Step 4: Start the Flask Application

```bash
python bankapp.py
```

The application runs at:

`http://127.0.0.1:5001`

### Step 5: Execute API Test Files

Open another terminal and execute the individual API test scripts.

**GET API – Account Balance**

```bash
python Get.py
```

**POST API – Add Beneficiary**

```bash
python Post.py
```

**DELETE API – Delete Beneficiary**

```bash
python Delete.py
```

**Basic API Methods**

```bash
python "BasicMethods(1).py"
```

## 📊 HTTP Methods Used

| HTTP Method | Functionality |
|---|---|
| GET | Retrieve account balance, beneficiaries and transactions |
| POST | Login, add beneficiary and transfer money |
| DELETE | Remove an existing beneficiary |

## 🧪 API Testing

The project uses Python Requests to test API endpoints.

Testing includes:

- Sending HTTP requests.
- Passing authentication headers.
- Sending JSON request data.
- Checking HTTP response status codes.
- Extracting JSON response data.
- Validating account balance using assertions.
- Verifying API responses.

## 📚 Learning Outcomes

Through this project, I gained practical knowledge of:

- REST API development using Flask.
- HTTP methods and status codes.
- API testing using Python Requests.
- JSON request and response handling.
- Bearer token authentication.
- CRUD operations.
- API endpoint validation.
- Backend application development.

## 👩‍💻 Author

**Kanishka S.**

Python | Flask | REST API | API Testing

---

⭐ If you find this project useful, feel free to explore the repository!
