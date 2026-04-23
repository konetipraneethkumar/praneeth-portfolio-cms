# Full-Stack Dynamic Portfolio & CMS

A high-performance, data-driven personal portfolio and custom Content Management System (CMS). This project allows for real-time portfolio updates through a secure, custom-built dashboard without requiring any code changes.

## 🚀 Live Demo
**Check out the live site:** [https://praneeth-portfolio.onrender.com](https://praneeth-portfolio-cms.onrender.com/) *(Replace with your actual URL)*

---

## 🛠️ Tech Stack

| Category | Technology |
| :--- | :--- |
| **Backend** | Python / Django |
| **Database** | PostgreSQL (Supabase) |
| **Media Hosting** | Cloudinary (CDN) |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Deployment** | Render.com, Gunicorn, Whitenoise |

---

## ✨ Key Features

* **Custom CMS Dashboard:** A password-protected administrative area to manage skills, profile data, and projects.
* **Dynamic Skills Engine:** Skill proficiency bars that automatically adjust their width based on database values.
* **Automated Media Pipeline:** Integrated Cloudinary API for high-speed image delivery and automatic optimization.
* **Cloud Persistence:** Uses Supabase as a robust relational database for permanent data storage.
* **Professional Security:** Implements Environment Variables and `.gitignore` to ensure API keys and passwords remain private.

---

## 📂 Project Architecture

* **`config/`**: Core project settings, WSGI configuration, and URL routing.
* **`portfolio/`**: Main application logic, including views, custom templates, and database interaction.
* **`staticfiles/`**: Production-ready CSS and asset directory handled by WhiteNoise.
* **`build.sh`**: Custom deployment script for automated migrations and static file collection.

---

## ⚙️ Local Development Instructions

To run this project locally for testing:

1.  **Clone the Repo:**
    ```bash
    git clone [https://github.com/konetipraneethkumar/praneeth-portfolio-cms.git](https://github.com/konetipraneethkumar/praneeth-portfolio-cms.git)
    cd praneeth-portfolio-cms
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup `.env` File:**
    Create a `.env` file in the root directory and add your Supabase, Cloudinary, and Admin secrets.

4.  **Run Server:**
    ```bash
    python manage.py runserver
    ```

---

## 👤 Author

**Koneti Praneeth Kumar**
* **Education:** B.Tech in CSE (3rd Year), CMR University
* **Focus:** Full Stack Development & AI Implementation
* **Languages:** Telugu, English

---

## 📄 License
This project is open-source. Feel free to use it as a foundation for your own portfolio!
