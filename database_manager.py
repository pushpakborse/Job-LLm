import pandas as pd
import os
from datetime import datetime
import hashlib
from config import DATABASE_CONFIG

class DatabaseManager:
    def __init__(self):
        self.jobs_file = DATABASE_CONFIG['csv_file']
        self.sent_jobs_file = DATABASE_CONFIG['sent_jobs_file']
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize CSV files"""
        for file, columns in [(self.jobs_file, ['job_id', 'title', 'company', 'location', 'experience', 'url', 'portal', 'job_posted_time', 'date_scraped']), 
                             (self.sent_jobs_file, ['job_id', 'date_sent'])]:
            if not os.path.exists(file):
                pd.DataFrame(columns=columns).to_csv(file, index=False)
    
    def generate_job_id(self, title, company, url):
        """Generate unique job ID"""
        return hashlib.md5(f"{title.lower()}{company.lower()}{url}".encode()).hexdigest()[:12]
    
    def save_jobs(self, jobs):
        """Clear old data and save fresh jobs"""
        if not jobs:
            return []
        
        # Clear old data and save new jobs
        new_df = pd.DataFrame(jobs)
        new_df.to_csv(self.jobs_file, index=False)
        
        # Clear sent jobs tracking
        pd.DataFrame(columns=['job_id', 'date_sent']).to_csv(self.sent_jobs_file, index=False)
        
        print(f"Cleared old data and saved {len(jobs)} new jobs")
        return jobs
    
    def get_unsent_jobs(self):
        """Get jobs that haven't been sent yet"""
        jobs_df = pd.read_csv(self.jobs_file)
        sent_df = pd.read_csv(self.sent_jobs_file)
        sent_ids = set(sent_df['job_id'].tolist())
        
        unsent_jobs = jobs_df[~jobs_df['job_id'].isin(sent_ids)]
        return unsent_jobs.to_dict('records')
    
    def mark_jobs_as_sent(self, job_ids):
        """Mark jobs as sent"""
        sent_df = pd.read_csv(self.sent_jobs_file)
        new_sent = pd.DataFrame({
            'job_id': job_ids,
            'date_sent': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')] * len(job_ids)
        })
        combined_df = pd.concat([sent_df, new_sent], ignore_index=True)
        combined_df.to_csv(self.sent_jobs_file, index=False)