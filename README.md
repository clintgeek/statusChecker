# statusChecker

Built as a lightweight monitoring service to learn Python,
FastAPI, type hints, testing, and API design while solving
a real operational problem.

A simple, lightweight website status and response-time monitoring tool built with Python, FastAPI, and requests. It allows you to define a list of target websites in a JSON configuration, check their status via a CLI tool, or expose the checks over a lightweight web API.

## Features

- **CLI Interface**: Quick and human-readable output of site statuses directly in your terminal.
- **REST API**: Built with FastAPI to query status checks dynamically.
- **Detailed Metrics**: Tracks HTTP status codes, response elapsed times (in milliseconds), and catches connection/request errors gracefully.
- **Configurable**: Define your monitored sites in a simple `sites.json` file.
- **Test Coverage**: Includes unit tests with mocked network requests using `pytest`.

---

## Getting Started

### Prerequisites

- Python 3.10+
- A virtual environment tool (`venv` or `virtualenv`)

### Installation

1. Clone the repository and navigate to the project directory:
   ```bash
   cd statusChecker
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies (e.g., `requests`, `fastapi`, `uvicorn`, `pytest`):
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: If you don't have a `requirements.txt` file, you can install the packages directly: `pip install requests fastapi uvicorn pytest`)*

---

## Configuration (`sites.json`)

Configure the sites you want to monitor by updating `sites.json` in the root of the project. The format is a JSON object with a `"domains"` array containing site objects:

```json
{
  "domains": [
    {
      "name": "GitHub",
      "url": "https://github.com"
    },
    {
      "name": "Google",
      "url": "https://google.com"
    }
  ]
}
```

---

## Usage

### 1. Command Line Interface (CLI)

To perform a quick status check of all configured sites and print the results to your terminal, run `checker.py` directly:

```bash
python3 checker.py
```

Example Output:
```text
--------------------------
GitHub: SUCCESS
URL: https://github.com (124 ms)
Status Code: 200
--------------------------
Google: SUCCESS
URL: https://google.com (85 ms)
Status Code: 200
--------------------------
```

### 2. Running the REST API

To start the FastAPI web server, run the app using `uvicorn`:

```bash
uvicorn main:app --reload
```

By default, the server runs on `http://127.0.0.1:8000`. You can access the interactive API documentation at `http://127.0.0.1:8000/docs`.

#### API Endpoints

- **GET `/status`**
  Checks all configured sites in `sites.json` and returns their status.
  
- **GET `/status/{site_name_or_url}`**
  Checks only the site matching the provided name or URL.

Example API Response:
```json
[
  {
    "name": "GitHub",
    "url": "https://github.com",
    "status_code": 200,
    "error_type": "",
    "error": "",
    "elapsed_ms": 124
  }
]
```

---

## Running Tests

We use `pytest` for unit testing. The test suite mocks all network requests using `unittest.mock`.

To run the tests, simply execute:
```bash
pytest
```

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
