# ⚡ TEMPORA

**TEMPORA** is a Python-based temporary email CLI tool that creates disposable mailboxes through the Mail.tm API and provides a simple terminal interface for managing them.

## ✨ Features

* 📧 Generate a temporary email address
* 🔐 Generate a random mailbox password
* 📨 Create a temporary Mail.tm account
* 🔑 Authenticate and obtain an API token
* 📥 View the inbox
* 🔄 Refresh the inbox
* 📖 Open and read messages

## 🛠️ Tech Stack

* Python
* Requests
* Colorama
* Mail.tm API

## 📁 Project Structure

```text
Tempora/
│
├── main.py
├── requirements.txt
├── README.md
├── modules/
│   ├── __init__.py
│   └── banner.py
│
└── src/
    ├── __init__.py
    ├── domain.py
    └── tempmail.py
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Tempora.git
cd Tempora
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Usage

Run TEMPORA from the project root:

```powershell
python main.py
```

TEMPORA will generate a temporary mailbox and display its credentials.

The mailbox menu provides:

```text
[R] Refresh Inbox
[O] Open Message
[Q] Quit
```

## 📦 Requirements

`requirements.txt`:

```text
requests
colorama
```

## 🔌 API

TEMPORA uses the **Mail.tm API** for disposable mailbox creation and message handling.

API workflow:

```text
Get available domain
        ↓
Create mailbox
        ↓
Authenticate
        ↓
Get inbox
        ↓
Read messages
```

## ⚠️ Disclaimer

TEMPORA is intended for **educational purposes, development, testing, and legitimate privacy use**.

Do not use disposable email services to bypass security controls, impersonate others, commit fraud, or violate the terms of services you interact with.

## 🧠 Planned Features

* OTP/code extraction
* Better inbox refresh handling
* Message timestamps
* Cleaner CLI menu
* Export mailbox information
* Improved error handling
* Session management

## 👨‍💻 Author

**thevigilante23**

TEMPORA was built as a Python learning project while exploring:

* REST APIs
* HTTP requests
* JSON
* Authentication tokens
* Python modules
* Functions and scope
* CLI development

## ⭐ Contributing

Contributions, improvements, and bug reports are welcome.

Fork the repository, make your changes, and submit a pull request.
