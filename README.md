# 📦 Inventory Management System API & CLI Client

A robust Full-Stack Python REST API and interactive Command Line Interface (CLI) application built with Flask and Python's `requests` library. This system simulates a retail inventory database and integrates seamlessly with the external **OpenFoodFacts API** to pull real-time grocery product details using barcodes.

---

##  Installation & Setup Instructions

### 1. Environment Activation
Ensure you are inside the project root folder directory, then initialize and boot your Python virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Dependency Management
Install the necessary package layout requirements using `pip`:
```bash
pip install flask requests pytest
```

---

##  Running the Application

This system requires running both components simultaneously across **two separate terminal tabs**:

### Tab 1: Initialize Backend REST API Server
```bash
python app.py
```
*The service will start executing locally at `http://localhost:5000`.*

### Tab 2: Execute Interactive CLI Client Portal
```bash
source venv/bin/activate
python cli_client.py
```

---

##  REST API Endpoint Reference Guide


| HTTP Method | Route Endpoint | Purpose / Operational Action | Expected Status Code |
| :--- | :--- | :--- | :--- |
| **GET** | `/inventory` | Fetch full catalog inventory listing | `200 OK` |
| **GET** | `/inventory/<id>` | Fetch single tracking product record details | `200 OK` / `404` |
| **POST** | `/inventory` | Insert custom or external item into data array | `201 Created` / `400` |
| **PATCH** | `/inventory/<id>` | Modify pricing metrics or structural stock targets | `200 OK` / `404` |
| **DELETE** | `/inventory/<id>` | Permanently remove product node allocation | `200 OK` / `404` |
| **GET** | `/external/search/<barcode>` | Query OpenFoodFacts servers for product schema data | `200 OK` / `404` |

---

##  Sample CLI Usage Examples

When running the interactive client dashboard menu (`cli_client.py`), select from indices 1-7:

*   **View Stock Directory (Option 1):** Instantly outputs all local array JSON records.
*   **Barcode Query Lookup (Option 3):** 
    *   Input a valid retail packaging barcode sequence (e.g., `737628011241` for Rice Noodles).
    *   The backend reaches across network pathways to aggregate the title, brand, and ingredient listings from OpenFoodFacts.
    *   Follow layout prompts (`y/n`) to append pricing parameters and persist the tracking object down into local memory.

---

##  Running the Automated Test Suite

We use `pytest` coupled with unit mock engines (`unittest.mock.patch`) to isolate network connectivity states and confirm core operational code performance metrics:
```bash
pytest
```
