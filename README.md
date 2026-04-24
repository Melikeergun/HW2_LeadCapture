# SE445 HW2: Lead Capture / Contact Intake

## 1. Project Overview & Architecture
This project fulfills the SE445 HW2 requirements for building a data input and persistence pipeline.
**Required Architecture:** `HTTP POST Request ({name, email, message}) → Connector → CRM/Database`

The system receives incoming Lead data (Name, Email, Message) via an HTTP POST Webhook and stores the captured data into a local SQLite Database acting as a Mock CRM.

## 2. File Descriptions
- **`hw2_workflow.py`**: The Webhook endpoint (Flask) acting as the connector. It receives the initial POST payload, validates it, and forwards it.
- **`mock_crm_api.py`**: The Mock CRM Database backend (Flask + SQLite). Receives the processed lead and saves it to the database.
- **`crm_database.db`**: SQLite database file (auto-generated) containing the `leads` table.
- **`test_request.py`**: Python script to automatically trigger an HTTP POST request to test the pipeline.
- **`requirements.txt`**: List of dependencies (Flask, requests).

## 3. How to Run Locally

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Mock CRM Database
In Terminal 1, run:
```bash
python mock_crm_api.py
```
*(Runs on port 5001)*

### Step 3: Start the Webhook Workflow
In Terminal 2, run:
```bash
python hw2_workflow.py
```
*(Runs on port 5000)*

## 4. How to Test the Endpoint
With both servers running, you can test the pipeline using Python or cURL.

**Using Python (Terminal 3):**
```bash
python test_request.py
```

**Using cURL (Terminal 3):**
```bash
curl -X POST http://127.0.0.1:5000/webhook \
     -H "Content-Type: application/json" \
     -d "{\"name\":\"Test User\", \"email\":\"test@example.com\", \"message\":\"I am interested in your product.\"}"
```

## 5. Database Verification
To verify that the data is permanently stored in `crm_database.db`, you can:
1. Open a browser and visit: [http://127.0.0.1:5001/api/leads](http://127.0.0.1:5001/api/leads)
2. Or use sqlite3 in your terminal:
```bash
sqlite3 crm_database.db
SELECT * FROM leads;
```
