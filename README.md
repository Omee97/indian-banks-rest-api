Here is a **more human-sounding**, clean, and simple explanation that only describes **the method I used to solve the problem**, plus a short, clear section on **how to run the project**.

---

# **Method I Used to Build the Indian Banks REST API**

To solve the problem of providing searchable Indian bank and branch information through an API, I followed a straightforward, modular approach:

### **1. Structured the Project**

I organized the code into separate folders—one for the application (`app/`) and one for the CSV files (`data/`). This kept everything clean and easy to maintain.

### **2. Set Up the Database**

I chose **SQLite** because it's lightweight and easy to work with.
Using SQLAlchemy, I created the database engine, session, and a `BankBranch` model to represent each branch in the `bank_branches` table.

### **3. Loaded Data from CSV Files**

I wrote a data-loading script that reads `banks.csv` and `branches.csv`, merges them, and inserts all the records into the SQLite database. This ensured that the API always had a complete and indexed dataset to work with.

### **4. Built FastAPI Endpoints**

I created three main endpoints:

- `/search` — to filter branches by city, state, bank name, or branch name
- `/banks` — to list all distinct bank names
- `/branches/{ifsc}` — to get details of a branch by IFSC

Each endpoint uses SQLAlchemy queries to fetch results from the database.

### **5. Implemented Flexible Search Logic**

For the search feature, I used case-insensitive partial matching (`ilike`), so users can search with incomplete or lowercase keywords.
Pagination was added using SQLAlchemy’s `offset` and `limit` to prevent returning huge result sets.

### **6. Built Clean Response Models**

I used Pydantic schemas to ensure that all API responses are well-structured and validated before being sent back to the user.

### **7. Added Unit Tests**

Finally, I wrote pytest tests to confirm that the search, bank listing, and IFSC lookup all work as expected.
This helps catch issues early and ensures consistent behavior.

---

# **How to Run This Project**

You can run the API on your local machine in just a few steps:

---

### **1. Install Dependencies**

```bash
cd e:\True\banks
pip install -r requirements.txt
```

---

### **2. Load the CSV Data (Recommended)**

This populates the SQLite `banks.db` file with all bank and branch records.

```bash
python -m app.load_data --banks data/banks.csv --branches data/branches.csv
```

---

### **3. Start the FastAPI Server**

```bash
uvicorn app.main:app --reload
```

After the server starts, open:

**[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**
to see and test all endpoints using the interactive Swagger UI.

---

### **4. Run Unit Tests**

```bash
pytest -q
```

---
