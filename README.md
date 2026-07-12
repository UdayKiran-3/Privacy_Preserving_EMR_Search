# 🔒 AI-Enhanced Privacy-Preserving EMR Search

An intelligent and secure **Electronic Medical Records (EMR) Search System** that enables authorized healthcare professionals to search encrypted patient records using natural language queries while preserving patient privacy and ensuring secure access control.

This project combines **Artificial Intelligence (AI), Natural Language Processing (NLP), Semantic Search, Cryptography, and Role-Based Access Control (RBAC)** to provide an efficient and privacy-preserving healthcare data retrieval system.

---

## 📌 Features

- 🔐 Secure User Authentication
- 📩 OTP-Based Login Verification
- 👨‍⚕️ Role-Based Access Control (Admin, Doctor, Nurse)
- 🔒 AES (Fernet) Encryption for Medical Records
- 🔑 SHA-256 Keyword Hashing
- 🤖 AI-Powered Semantic Search
- 🔍 Natural Language Query Processing
- 🚫 Intelligent Access Revocation
- 📄 Encrypted EMR Storage
- 📊 User-Friendly Dashboard

---

## 🛠️ Tech Stack

### Backend
- Python
- Django

### Database
- SQLite

### Artificial Intelligence
- Sentence Transformers
- Natural Language Processing

### Security
- Cryptography (Fernet AES)
- SHA-256 Hashing

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

---

## 📂 Project Structure

```
Privacy_Preserving_EMR_Search/
│
├── Privacy_Preserving_EMR_Search/    # Django project settings
├── users/                            # Application modules
├── templates/                        # HTML Templates
├── static/                           # CSS, JS, Images
├── manage.py                         # Django entry point
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Privacy_Preserving_EMR_Search.git
```

### Navigate to the Project

```bash
cd Privacy_Preserving_EMR_Search
```

### Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Database Migrations

```bash
python manage.py migrate
```

### Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 👥 User Roles

### 👨‍💼 Admin

- Manage Users
- Upload EMRs
- Assign Roles
- Revoke User Access
- Manage Encrypted Records

### 👨‍⚕️ Doctor

- Search Patient Records
- View Authorized Medical Data
- Access Semantic Search

### 👩‍⚕️ Nurse

- View Assigned Patient Records
- Search Authorized EMRs

---

## 🔒 Security Features

- AES (Fernet) Encryption
- SHA-256 Secure Keyword Hashing
- OTP Authentication
- Role-Based Access Control (RBAC)
- Intelligent Access Revocation
- Secure Medical Record Retrieval

---

## 🧠 AI Features

- Natural Language Query Processing
- Semantic Search using Sentence Transformers
- Intelligent Medical Keyword Matching
- Fast Encrypted Record Retrieval

---

## 📸 Screenshots

<img width="1884" height="500" alt="Admin_Overview" src="https://github.com/user-attachments/assets/c7a80bd1-e1c5-48ec-884f-c327818ecb57" />
<img width="591" height="846" alt="Admin_login" src="https://github.com/user-attachments/assets/fa489dab-fa1f-4300-bf72-89502cada7da" />
<img width="1848" height="783" alt="Admin_EMR Records" src="https://github.com/user-attachments/assets/71111e51-ec0d-4678-aa44-e6290e80cfef" />
<img width="1880" height="861" alt="User_Interface" src="https://github.com/user-attachments/assets/377b0580-5c45-4569-84e3-3fc5eb3ed519" />
<img width="1839" height="576" alt="Searchlogs" src="https://github.com/user-attachments/assets/c5ed012c-12c3-4302-afe6-7124f3174f52" />
<img width="550" height="670" alt="OTP_Verfication" src="https://github.com/user-attachments/assets/7bb6747c-3b1f-4235-bc99-33e41dfa5bad" />
<img width="1905" height="854" alt="Nurse_Dashboard" src="https://github.com/user-attachments/assets/887a1bf6-a8ca-4eca-80d3-61d65b6cf791" />
<img width="1889" height="854" alt="Doctor_Dashboard" src="https://github.com/user-attachments/assets/ea956d75-b8fd-4848-999a-07ac79964844" />
<img width="1859" height="777" alt="Admin_UserManagement" src="https://github.com/user-attachments/assets/87f7c494-2075-4cbc-a994-e8242672798d" />
<img width="1854" height="526" alt="Admin_Patients" src="https://github.com/user-attachments/assets/d612a207-7738-4e4b-8cab-e1543e677a12" />


Example:

```
screenshots/
├── login.png
├── dashboard.png
├── search.png
└── results.png
```

---

## 🔮 Future Enhancements

- Cloud Deployment
- Multi-Factor Authentication (MFA)
- Blockchain-Based Medical Record Storage
- Audit Logs
- Voice-Based Medical Search
- AI-Assisted Diagnosis Support
- Email Notifications
- Docker Deployment

---

## 📚 Learning Outcomes

This project demonstrates practical implementation of:

- Artificial Intelligence
- Natural Language Processing
- Semantic Search
- Data Encryption
- Healthcare Information Security
- Django Web Development
- Role-Based Authentication
- Secure Database Management

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📄 License

This project is developed for educational and academic purposes.

---

## 👨‍💻 Author

**Malleboina Uday Kiran**

B.Tech – Information Technology

TKR College of Engineering and Technology

📧 Email: udaymalleboina@gmail.com

🔗 LinkedIn: www.linkedin.com/in/udaykiranmalleboina

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub. It helps others discover the project and supports future improvements.
