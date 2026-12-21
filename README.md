# Python REST API Automation Labs 🐍🔗

A structured collection of hands-on Python automation labs built with **`requests`**, **`pytest`**, **`jsonpath-ng`**, and **`Faker`**. Covers the complete REST API lifecycle—from CRUD operations and multi-format payloads to authentication flows, response header/cookie inspection, complex JSON parsing, and multi-step API chaining.

---

## 📂 Repository Structure

```text
python-api-automation-labs/
├── 01_http_method/              # Core HTTP methods (GET, POST, PUT, DELETE) & pytest execution basics
├── 02_payloads_and_params/      # Request payloads (dict, JSON strings, classes, external JSON) & fixtures
├── 03_authentication/           # Basic/Digest Auth, API Keys, Bearer Tokens & OAuth 2.0 token flows
├── 04_files_cookies_headers/    # Multipart file uploads/downloads, response headers & cookie handling
├── 05_complex_json_parsing/     # Extracting deeply nested JSON fields using jsonpath-ng
├── 06_api_chaining/             # Multi-step stateful API chains (POST -> GET -> PUT -> DELETE) & conftest fixtures
├── .env.example                 # Environment variable template (secrets excluded via .gitignore)
└── requirements.txt             # Project dependencies
```

---

## 🛠️ Tech Stack & Libraries

- **HTTP & API Client:** `requests`
- **Test Runner & Fixtures:** `pytest` (`conftest.py`, custom fixtures, ordered execution)
- **Data Parsing & Generation:** `jsonpath-ng`, `Faker`, Python `json` & `dataclasses`
- **Secret Management:** `python-dotenv`

---

## 🚀 Setup & Usage

### 1. Clone the Repository
```bash
git clone https://github.com/itsloni/python-api-automation-labs
cd python-api-automation-labs
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory for API keys or OAuth credentials:
```env
API_KEY=your_api_key_here
CLIENT_ID=your_oauth_client_id
CLIENT_SECRET=your_oauth_client_secret
```

### 4. Run Any Lab Module
Use `-s -v` with `pytest` to view verbose test status alongside printed API responses:
```bash
pytest -s -v 06_api_chaining/
```

---

## 🔒 Security & Engineering Practices

- **Credential Hygiene:** All API keys, bearer tokens, and OAuth client secrets are loaded dynamically from `.env` and excluded from version control via `.gitignore`.
- **Stateful API Chaining:** Demonstrates passing dynamic resource IDs and auth tokens across dependent requests—the foundational pattern behind automated threat-intel enrichment and SOAR playbooks.
