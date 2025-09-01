# DevOps Job Scraper & Email Notifier

Automated system for scraping DevOps jobs from multiple portals and sending daily email notifications.

## Features

- **Multi-Portal Scraping**: Naukri, Indeed, LinkedIn, Glassdoor
- **Smart Filtering**: DevOps roles, 0-3 years experience, Pune/Remote locations
- **Duplicate Prevention**: Tracks sent jobs to avoid duplicates
- **Daily Scheduling**: Automated daily runs at 6 AM
- **Email Notifications**: HTML formatted emails with job details
- **Logging**: Comprehensive logging for monitoring and debugging

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
1. Copy `.env.example` to `.env`
2. Fill in your email credentials:
```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
RECIPIENT_EMAIL=recipient@gmail.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

**Note**: For Gmail, use App Password instead of regular password.

### 3. Test the System
Run once to test:
```bash
python run_once.py
```

### 4. Start Daily Scheduler
```bash
python scheduler.py
```

## Project Structure

```
Jobs posting/
├── scrapers/
│   ├── __init__.py
│   ├── base_scraper.py      # Base scraper class
│   ├── naukri_scraper.py    # Naukri scraper
│   ├── indeed_scraper.py    # Indeed scraper
│   ├── linkedin_scraper.py  # LinkedIn scraper
│   └── glassdoor_scraper.py # Glassdoor scraper
├── config.py                # Configuration settings
├── database_manager.py      # Job storage and duplicate handling
├── job_filter.py           # Job filtering logic
├── email_sender.py         # Email notification system
├── job_scraper_manager.py  # Main orchestrator
├── scheduler.py            # Daily scheduler
├── run_once.py            # One-time test runner
├── requirements.txt       # Dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## Configuration

### Job Filters (config.py)
- **Role**: DevOps, Dev Ops, Development Operations, SRE
- **Experience**: 0-3 years, Fresher, Entry Level
- **Location**: Pune, Remote, Work from Home

### Email Settings
- HTML formatted emails with job cards
- Plain text fallback
- Configurable SMTP settings

### Database
- CSV-based storage (jobs_database.csv, sent_jobs.csv)
- Automatic duplicate detection using job hashes
- Tracks sent jobs to prevent re-sending

## Usage

### One-time Run
```bash
python run_once.py
```

### Daily Scheduler
```bash
python scheduler.py
```

### Manual Processing
```python
from job_scraper_manager import JobScraperManager

manager = JobScraperManager()
jobs_count = manager.process_jobs()
print(f"Processed {jobs_count} jobs")
```

## Logs

- `job_scraper.log`: Main application logs
- `scheduler.log`: Scheduler-specific logs
- Console output for real-time monitoring

## Troubleshooting

### Common Issues

1. **Chrome Driver Issues**
   - Automatically managed by webdriver-manager
   - Runs in headless mode

2. **Email Authentication**
   - Use App Password for Gmail
   - Enable 2-factor authentication
   - Check SMTP settings

3. **Scraping Failures**
   - Check internet connection
   - Verify portal websites are accessible
   - Review logs for specific errors

4. **No Jobs Found**
   - Verify filter criteria in config.py
   - Check if portals have matching jobs
   - Review scraper selectors (may need updates)

### Extending the System

#### Add New Portal
1. Create new scraper in `scrapers/` directory
2. Inherit from `BaseScraper`
3. Implement `scrape_jobs()` method
4. Add to `JobScraperManager.scrapers`

#### Modify Filters
Edit `JOB_FILTERS` in `config.py`:
```python
JOB_FILTERS = {
    'role': 'Your Role',
    'experience_max': 5,
    'locations': ['Your City', 'Remote']
}
```

## Security Notes

- Store credentials in `.env` file (not in code)
- Use App Passwords for email authentication
- Run in headless mode to avoid detection
- Respect portal rate limits and terms of service

## Disclaimer

This tool is for personal job searching only. Ensure compliance with job portal terms of service. Do not use for commercial purposes or aggressive scraping.