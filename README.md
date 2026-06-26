# Django Job Aggregator

A Django-based Job Aggregator that collects job listings from online sources, stores them in a database, and provides a searchable web interface for users.

## Features

* Job scraping using BeautifulSoup
* Django Admin Dashboard
* Job listing management
* Search functionality
* PostgreSQL/SQLite database support
* Responsive web interface
* Duplicate job prevention
* Automated data collection

## Tech Stack

* Python
* Django
* BeautifulSoup4
* Requests
* SQLite / PostgreSQL
* HTML
* CSS
* Bootstrap

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/django-job-aggregator.git
cd django-job-aggregator
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Migrations

```bash
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Start Development Server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

## Running the Scraper

```bash
python manage.py scrape_jobs
```

The scraper will collect job listings and save them to the database.

## Project Structure

```text
django-job-aggregator/
│
├── config/
├── jobs/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── management/
│       └── commands/
│           └── scrape_jobs.py
│
├── templates/
├── static/
├── db.sqlite3
├── manage.py
└── requirements.txt
```

## Future Improvements

* User Authentication
* Save Favorite Jobs
* REST API
* Email Notifications
* Celery Scheduled Scraping
* Advanced Filtering
* Docker Deployment

## License

This project is for educational and portfolio purposes.
