# Job Application & Resume Tracker

This is a full-stack Django web application for tracking job applications and resume versions.

## Features

- Add, edit, and delete job applications
- Track job status such as Applied, Interview, Offer, and Rejected
- Store job title, company, location, job link, date applied, notes, and resume used
- Upload and manage resume versions
- Scrape basic page information from a job posting URL
- Dashboard with application statistics

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Requests
- BeautifulSoup

## How to Run the Project

Clone the repository:

```bash
git clone https://github.com/mattf7171/job-application-tracker.git
cd job-application-tracker
```
## Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Run migrations:

python manage.py migrate

Start the server:

python manage.py runserver
