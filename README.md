# 📝 AutoReadMeGen

**AutoReadMeGen** is a Python + Gemini powered tool that automatically generates a complete, polished `README.md` for any project.

It scans:

- Project directory structure
- Python files
- Functions & classes
- Code snippets
- Frameworks (FastAPI / Flask / Django)
- Dependencies (`pyproject.toml`)

Then generates a **clean, professional README.md** using a structured GenAI prompt.

---

## 🚀 Features

### ✅ Automatic Project Scanning

- Reads folder structure
- Reads Python files
- Extracts functions & classes
- Detects frameworks
- Extracts code samples
- Collects dependencies

### ✅ AI-Generated README

- Clean GitHub-ready markdown
- Auto-generated badges
- Features section
- Project tree
- How to run
- Dependencies
- Code samples section

### ✅ Framework Detection

Detects automatically:

- **FastAPI**
- **Flask**
- **Django**

### ✅ Uses `uv` for Fast Execution

AutoReadMeGen runs inside a `uv` environment for fast dependency management and isolated execution.

---

## 📂 Project Structure

```
autodoc_forge/
│── main.py
│── scanner.py
│── readme_generator.py
│── pyproject.toml
│── .env
│── README.md (generated)
```

---

## ⚙️ Installation

### 1️⃣ Clone the project

```bash
git clone https://github.com/Abhijit0303/AutoReadmeGen.git
cd AutoReadMeGen
```

### 2️⃣ Install dependencies using **uv** (recommended)

```bash
uv sync
```

### 3️⃣ Add your Gemini API key

Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## ▶️ Usage

### Generate README for the current project:

```bash
uv run main.py
```

Or without uv:

```bash
python main.py
```

This generates:

```
README.md
```

automatically.

---

## 🧠 How It Works

### 1. `scanner.py`

Walks through your project and extracts:

- Files
- Directory tree
- Python classes
- Python functions
- Code snippets
- Dependencies
- Framework detection

### 2. `readme_generator.py`

Sends metadata to Gemini using:

- Structured prompts
- Token-optimized JSON
- Retry logic for quota safety

### 3. `main.py`

Coordinates scanning + readme generation.

---

## 🔧 Example Output

Your README.md will contain:

- Header
- Badges
- Project description
- Features
- Tree
- How to run
- Code samples
- Dependencies

Everything clean, formatted, and production-ready.

---

## 📄 Sample Command

```bash
uv run main.py
```

---

## 🏁 Status

AutoReadMeGen v1.0
Stable, clean, and ready to showcase.

---

## 👨‍💻 Author

[ABHIJIT]

Built with 💙 and Python.
Designed for developers who hate writing README files manually.
