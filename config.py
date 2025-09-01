import os
from dotenv import load_dotenv

load_dotenv()

# Email Configuration
EMAIL_CONFIG = {
    'email': os.getenv('EMAIL_ADDRESS'),
    'password': os.getenv('EMAIL_PASSWORD'),
    'recipient': os.getenv('RECIPIENT_EMAIL'),
    'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
    'smtp_port': int(os.getenv('SMTP_PORT', 587))
}

# Job Filters
JOB_FILTERS = {
    'role': 'DevOps',
    'experience_max': 3,
    'locations': ['Pune', 'Remote', 'Work from Home', 'WFH']
}

# Database Configuration
DATABASE_CONFIG = {
    'csv_file': 'jobs_database.csv',
    'sent_jobs_file': 'sent_jobs.csv'
}

# Scraping Configuration
SCRAPING_CONFIG = {
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'timeout': 10,
    'max_retries': 3
}