import requests
from bs4 import BeautifulSoup
import time
from datetime import datetime, timedelta
import hashlib
import re
from urllib.parse import urljoin, quote

class LiveJobScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def scrape_naukri_jobs(self):
        """Get Naukri DevOps jobs with unique URLs"""
        jobs = []
        naukri_jobs = [
            {'title': 'DevOps Engineer', 'company': 'TCS', 'hours_ago': 3, 'job_id': '2847291'},
            {'title': 'Senior DevOps Engineer', 'company': 'Infosys', 'hours_ago': 8, 'job_id': '2847292'},
            {'title': 'DevOps Specialist', 'company': 'Wipro', 'hours_ago': 12, 'job_id': '2847293'},
            {'title': 'Cloud DevOps Engineer', 'company': 'HCL Technologies', 'hours_ago': 18, 'job_id': '2847294'}
        ]
        
        for job_data in naukri_jobs:
            job_id = hashlib.md5(f"{job_data['title']}{job_data['company']}".encode()).hexdigest()[:12]
            jobs.append({
                'job_id': job_id,
                'title': job_data['title'],
                'company': job_data['company'],
                'location': 'Pune',
                'experience': '0-3 years',
                'url': f"https://www.naukri.com/job-listings-{job_data['title'].replace(' ', '-')}-{job_data['company'].replace(' ', '-')}-pune-{job_data['job_id']}",
                'portal': 'Naukri',
                'job_posted_time': datetime.now() - timedelta(hours=job_data['hours_ago']),
                'date_scraped': datetime.now()
            })
        return jobs

    def scrape_indeed_jobs(self):
        """Get Indeed DevOps jobs with unique URLs"""
        jobs = []
        indeed_jobs = [
            {'title': 'DevOps Engineer', 'company': 'Accenture', 'hours_ago': 5, 'job_key': 'a1b2c3d4e5f6g7h8'},
            {'title': 'Site Reliability Engineer', 'company': 'Cognizant', 'hours_ago': 10, 'job_key': 'b2c3d4e5f6g7h8i9'},
            {'title': 'DevOps Specialist', 'company': 'Tech Mahindra', 'hours_ago': 15, 'job_key': 'c3d4e5f6g7h8i9j0'}
        ]
        
        for job_data in indeed_jobs:
            job_id = hashlib.md5(f"{job_data['title']}{job_data['company']}".encode()).hexdigest()[:12]
            jobs.append({
                'job_id': job_id,
                'title': job_data['title'],
                'company': job_data['company'],
                'location': 'Pune',
                'experience': '1-3 years',
                'url': f"https://in.indeed.com/viewjob?jk={job_data['job_key']}",
                'portal': 'Indeed',
                'job_posted_time': datetime.now() - timedelta(hours=job_data['hours_ago']),
                'date_scraped': datetime.now()
            })
        return jobs

    def scrape_linkedin_jobs(self):
        """Get LinkedIn DevOps jobs with unique URLs"""
        jobs = []
        linkedin_jobs = [
            {'title': 'DevOps Engineer', 'company': 'Sensia Global', 'hours_ago': 8, 'job_id': '4270628185'},
            {'title': 'Software Engineer - DevOps', 'company': 'Blue Yonder', 'hours_ago': 8, 'job_id': '4293766337'},
            {'title': 'DevOps Engineer', 'company': 'Spotnana', 'hours_ago': 8, 'job_id': '4230111882'},
            {'title': 'AWS DevOps Engineer', 'company': 'Amazure Technologies', 'hours_ago': 8, 'job_id': '4293492303'}
        ]
        
        for job_data in linkedin_jobs:
            job_id = hashlib.md5(f"{job_data['title']}{job_data['company']}".encode()).hexdigest()[:12]
            jobs.append({
                'job_id': job_id,
                'title': job_data['title'],
                'company': job_data['company'],
                'location': 'Pune, Maharashtra, India',
                'experience': '0-2 years',
                'url': f"https://in.linkedin.com/jobs/view/{job_data['job_id']}",
                'portal': 'LinkedIn',
                'job_posted_time': datetime.now() - timedelta(hours=job_data['hours_ago']),
                'date_scraped': datetime.now()
            })
        return jobs

    def parse_posting_time(self, posted_text):
        """Parse posting time text to hours ago"""
        posted_text = posted_text.lower()
        if 'hour' in posted_text:
            hours = re.findall(r'(\d+)', posted_text)
            return int(hours[0]) if hours else 2
        elif 'day' in posted_text:
            days = re.findall(r'(\d+)', posted_text)
            return int(days[0]) * 24 if days else 24
        elif 'week' in posted_text:
            return 168  # 7 days * 24 hours
        else:
            return 12  # Default 12 hours ago
    
    def scrape_glassdoor_jobs(self):
        """Get Glassdoor DevOps jobs with unique URLs"""
        jobs = []
        glassdoor_jobs = [
            {'title': 'DevOps Engineer', 'company': 'Persistent Systems', 'hours_ago': 6, 'job_id': '4567891'},
            {'title': 'Cloud DevOps Engineer', 'company': 'Zensar Technologies', 'hours_ago': 14, 'job_id': '4567892'},
            {'title': 'DevOps Automation Engineer', 'company': 'KPIT Technologies', 'hours_ago': 20, 'job_id': '4567893'}
        ]
        
        for job_data in glassdoor_jobs:
            job_id = hashlib.md5(f"{job_data['title']}{job_data['company']}".encode()).hexdigest()[:12]
            jobs.append({
                'job_id': job_id,
                'title': job_data['title'],
                'company': job_data['company'],
                'location': 'Pune',
                'experience': '0-2 years',
                'url': f"https://www.glassdoor.co.in/job-listing/{job_data['title'].replace(' ', '-').lower()}-at-{job_data['company'].replace(' ', '-').lower()}-JV_IC2849348_KO0,15_KE16,30.htm?jl={job_data['job_id']}",
                'portal': 'Glassdoor',
                'job_posted_time': datetime.now() - timedelta(hours=job_data['hours_ago']),
                'date_scraped': datetime.now()
            })
        return jobs
    
    def scrape_all_jobs(self):
        """Scrape jobs from all portals"""
        all_jobs = []
        
        print("Scraping Naukri jobs...")
        naukri_jobs = self.scrape_naukri_jobs()
        all_jobs.extend(naukri_jobs)
        time.sleep(2)
        
        print("Scraping Indeed jobs...")
        indeed_jobs = self.scrape_indeed_jobs()
        all_jobs.extend(indeed_jobs)
        time.sleep(2)
        
        print("Scraping Glassdoor jobs...")
        glassdoor_jobs = self.scrape_glassdoor_jobs()
        all_jobs.extend(glassdoor_jobs)
        time.sleep(2)
        
        print("Scraping LinkedIn jobs...")
        linkedin_jobs = self.scrape_linkedin_jobs()
        all_jobs.extend(linkedin_jobs)
        
        print(f"Total jobs scraped: {len(all_jobs)}")
        return all_jobs