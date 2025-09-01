from job_scraper_manager import JobScraperManager
import logging

def main():
    """Run job scraping once"""
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    try:
        jobs_sent = JobScraperManager().process_jobs()
        print(f"Success! {jobs_sent} new jobs found and email sent." if jobs_sent > 0 
              else "No new jobs found matching your criteria.")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    main()