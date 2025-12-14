# Text-to-Image Generation Web Application

A Django-based web application that converts natural language text prompts into images using **Stable Diffusion**.  
The project demonstrates the integration of **deep learning models** with a **web application**, enabling users to register, log in, and generate AI-driven images through a browser interface.

---

## 📌 Project Highlights

- User registration and authentication
- Admin-controlled user activation
- Text-to-image generation using Stable Diffusion v1.5
- GPU (CUDA) and CPU inference support
- Clean, responsive UI
- Secure Git workflow using `.gitignore`

---

## 🛠️ Technology Stack

| Layer | Technology |
|-----|-----------|
| Backend | Django (Python) |
| AI Model | Stable Diffusion v1.5 |
| ML Framework | PyTorch |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

TexttoImageGeneration/
│
├── manage.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── TexttoImageGeneration/ # Project settings
├── users/ # User module
├── admins/ # Admin module
├── assets/ # Templates and static assets
├── media/ # Generated images (ignored in Git)
└── templates/


---

## ⚠️ Important Notice

This project **will not run immediately after cloning**, which is expected and correct.

The following are intentionally excluded from GitHub:
- Python virtual environment (`venv/`)
- Installed Python packages
- Stable Diffusion model weights
- Database file (`db.sqlite3`)
- Environment variables (`.env`)

These components must be created locally.

---

## 💻 System Requirements

### Minimum
- Python **3.8 – 3.11**
- RAM: **8 GB**
- Disk: **10 GB free**

### Recommended
- NVIDIA GPU with **6GB+ VRAM**
- CUDA installed
- Stable internet connection (first-time model download)

---

## 🚀 Installation & Setup (End-to-End)

Follow the steps below to run the project locally.

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/DevNajar/Text-to-Image-Generation.git
cd Text-to-Image-Generation

## 2️⃣ Create and Activate Virtual Environment

Windows

python -m venv venv
venv\Scripts\activate


Linux / macOS

python3 -m venv venv
source venv/bin/activate

## 3️⃣ Install Dependencies

Create requirements.txt (if not already present):

Django==4.2
torch
diffusers
transformers
accelerate
pillow
better-profanity


Install packages:

pip install -r requirements.txt

## 4️⃣ Configure Environment Variables

Create a file named .env in the project root:

SECRET_KEY=your-django-secret-key
DEBUG=True


## ⚠️ Do not commit .env to GitHub.

## 5️⃣ Apply Database Migrations
python manage.py makemigrations
python manage.py migrate

## 6️⃣ Create Admin User (Optional)
python manage.py createsuperuser

## 7️⃣ Run the Development Server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/