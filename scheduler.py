import schedule
import time
from job_scraper_manager import JobScraperManager
import logging

def run_job_scraping():
    """Run job scraping"""
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                       handlers=[logging.FileHandler('scheduler.log'), logging.StreamHandler()])
    logger = logging.getLogger(__name__)
    
    logger.info("Starting scheduled job scraping")
    try:
        jobs_sent = JobScraperManager().process_jobs()
        logger.info(f"Completed: {jobs_sent} jobs processed")
    except Exception as e:
        logger.error(f"Scheduling error: {e}")

def main():
    """Main scheduler"""
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    logger.info("Starting scheduler - daily at 6:00 AM")
    schedule.every().day.at("06:00").do(run_job_scraping)
    
    # Run once immediately
    run_job_scraping()
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)
    except KeyboardInterrupt:
        logger.info("Scheduler stopped")

if __name__ == "__main__":
    main()