import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import logging
from config import EMAIL_CONFIG

class EmailSender:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def create_html_email(self, jobs):
        """Create HTML email"""
        html = f"""
        <html><body style="font-family: Arial, sans-serif; margin: 20px;">
        <h1 style="color: #2c3e50;">Daily DevOps Jobs - {datetime.now().strftime('%B %d, %Y')}</h1>
        <p>Found <strong>{len(jobs)}</strong> new DevOps opportunities!</p>
        """
        
        for job in jobs:
            html += f"""
            <div style="border: 1px solid #ddd; margin: 15px 0; padding: 15px; border-radius: 5px; background-color: #f9f9f9;">
                <div style="color: #3498db; font-weight: bold; font-size: 18px;">{job['title']}</div>
                <div style="color: #e74c3c; font-weight: bold;">Company: {job['company']}</div>
                <div>Location: {job['location']}</div>
                <div>Experience: {job['experience']}</div>
                <div>Portal: {job['portal']}</div>
                <div>Posted: {job.get('job_posted_time', 'Recently')}</div>
                <a href="{job['url']}" style="background-color: #27ae60; color: white; padding: 8px 15px; text-decoration: none; border-radius: 3px; display: inline-block; margin-top: 10px;">Apply Now</a>
            </div>
            """
        
        html += "<hr><p><em>Automated DevOps job alerts for Pune/Remote positions.</em></p></body></html>"
        return html
    
    def create_text_email(self, jobs):
        """Create text email"""
        text = f"Daily DevOps Jobs - {datetime.now().strftime('%B %d, %Y')}\n{'='*50}\n\nFound {len(jobs)} new DevOps opportunities!\n\n"
        
        for i, job in enumerate(jobs, 1):
            text += f"Job #{i}:\nTitle: {job['title']}\nCompany: {job['company']}\nLocation: {job['location']}\nExperience: {job['experience']}\nPortal: {job['portal']}\nPosted: {job.get('job_posted_time', 'Recently')}\nApply: {job['url']}\n{'-'*40}\n"
        
        text += "\nAutomated DevOps job alerts for Pune/Remote positions.\n"
        return text
    
    def send_email(self, jobs):
        """Send email with job listings"""
        if not jobs:
            self.logger.info("No jobs to send")
            return False
        
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"🚀 {len(jobs)} New DevOps Jobs - {datetime.now().strftime('%Y-%m-%d')}"
            msg['From'] = EMAIL_CONFIG['email']
            msg['To'] = EMAIL_CONFIG['recipient']
            
            # Create both HTML and text versions
            text_content = self.create_text_email(jobs)
            html_content = self.create_html_email(jobs)
            
            # Attach parts
            text_part = MIMEText(text_content, 'plain')
            html_part = MIMEText(html_content, 'html')
            
            msg.attach(text_part)
            msg.attach(html_part)
            
            # Send email
            with smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port']) as server:
                server.starttls()
                server.login(EMAIL_CONFIG['email'], EMAIL_CONFIG['password'])
                server.send_message(msg)
            
            self.logger.info(f"Email sent successfully with {len(jobs)} jobs")
            return True
            
        except Exception as e:
            self.logger.error(f"Error sending email: {e}")
            return False