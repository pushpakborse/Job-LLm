from scrapers.live_job_scraper import LiveJobScraper
from job_filter import JobFilter
from database_manager import DatabaseManager
from formspree_sender import FormspreeEmailSender
import logging

class JobScraperManager:
    def __init__(self):
        self.scraper = LiveJobScraper()
        self.filter = JobFilter()
        self.db = DatabaseManager()
        self.email = FormspreeEmailSender()
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                          handlers=[logging.FileHandler('job_scraper.log'), logging.StreamHandler()])
        self.logger = logging.getLogger(__name__)
    
    def scrape_all_portals(self):
        """Scrape jobs from portals"""
        try:
            self.logger.info("Starting job scraping...")
            jobs = self.scraper.scrape_all_jobs()
            self.logger.info(f"Scraped {len(jobs)} jobs")
            return jobs
        except Exception as e:
            self.logger.error(f"Scraping error: {e}")
            return []
    
    def process_jobs(self):
        """Process jobs: scrape, filter, save, send"""
        try:
            self.logger.info("Processing jobs...")
            
            raw_jobs = self.scrape_all_portals()
            filtered_jobs = self.filter.filter_jobs(raw_jobs)
            self.logger.info(f"Filtered to {len(filtered_jobs)} jobs")
            
            new_jobs = self.db.save_jobs(filtered_jobs)
            unsent_jobs = self.db.get_unsent_jobs()
            self.logger.info(f"Found {len(unsent_jobs)} unsent jobs")
            
            if unsent_jobs:
                if self.email.send_email(unsent_jobs):
                    self.db.mark_jobs_as_sent([job['job_id'] for job in unsent_jobs])
                    self.logger.info(f"Sent email with {len(unsent_jobs)} jobs")
                else:
                    self.logger.error("Email sending failed")
            else:
                self.logger.info("No new jobs to send")
            
            return len(unsent_jobs)
            
        except Exception as e:
            self.logger.error(f"Processing error: {e}")
            return 0

if __name__ == "__main__":
    manager = JobScraperManager()
    jobs_sent = manager.process_jobs()
    print(f"Process completed. {jobs_sent} jobs processed.")