import re
from datetime import datetime, timedelta
from config import JOB_FILTERS

class JobFilter:
    def __init__(self):
        self.role_keywords = ['devops', 'dev ops', 'sre', 'site reliability']
        self.experience_keywords = ['fresher', '0-1', '0-2', '0-3', '1-2', '1-3', '2-3', 'entry level', 'junior']
        self.location_keywords = [loc.lower() for loc in JOB_FILTERS['locations']]
    
    def extract_experience_years(self, experience_text):
        """Extract years from experience text"""
        if not experience_text:
            return None
        
        text = experience_text.lower()
        if any(keyword in text for keyword in ['fresher', 'entry level', 'junior', '0 year']):
            return 0
        
        for pattern in [r'(\d+)\s*-\s*(\d+)\s*year', r'(\d+)\s*to\s*(\d+)\s*year', r'(\d+)\s*year']:
            matches = re.findall(pattern, text)
            if matches:
                return int(matches[0][-1]) if isinstance(matches[0], tuple) else int(matches[0])
        return None
    
    def is_devops_role(self, title):
        """Check if DevOps role"""
        return any(keyword in title.lower() for keyword in self.role_keywords)
    
    def is_valid_experience(self, experience_text):
        """Check if experience is valid (0-3 years)"""
        years = self.extract_experience_years(experience_text)
        if years is None:
            return any(keyword in (experience_text or "").lower() for keyword in self.experience_keywords)
        return years <= JOB_FILTERS['experience_max']
    
    def is_valid_location(self, location):
        """Check if location is valid"""
        return location and any(keyword in location.lower() for keyword in self.location_keywords)
    
    def is_posted_within_24hrs(self, job_posted_time):
        """Check if job was posted within last 24 hours"""
        if not job_posted_time:
            return False
        
        if isinstance(job_posted_time, str):
            try:
                job_posted_time = datetime.fromisoformat(job_posted_time.replace('Z', '+00:00'))
            except:
                return False
        
        cutoff_time = datetime.now() - timedelta(hours=24)
        return job_posted_time >= cutoff_time
    
    def filter_jobs(self, jobs):
        """Filter jobs by criteria - apply 24hr filter AFTER scraping all jobs"""
        filtered_jobs = []
        for job in jobs:
            if (self.is_devops_role(job.get('title', '')) and
                self.is_valid_experience(job.get('experience', '')) and
                self.is_valid_location(job.get('location', ''))):
                # Only add jobs posted within 24 hours
                if self.is_posted_within_24hrs(job.get('job_posted_time')):
                    filtered_jobs.append(job)
        return filtered_jobs