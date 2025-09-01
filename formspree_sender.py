import requests
from datetime import datetime

class FormspreeEmailSender:
    def __init__(self):
        self.endpoint = "https://formspree.io/f/xyzdpdyd"
        self.recipient = "pushpakborse7124@gmail.com"
    
    def create_html_table(self, jobs):
        """Create simple HTML table for better email compatibility"""
        html = f"""
<h2>🚀 DevOps Jobs Alert - {datetime.now().strftime('%B %d, %Y')}</h2>
<table border="1" cellpadding="10" cellspacing="0" style="width:100%; border-collapse:collapse; font-family:Arial,sans-serif;">
    <tr style="background-color:#4CAF50; color:white;">
        <th>Job Title</th>
        <th>Company</th>
        <th>Location</th>
        <th>Experience</th>
        <th>Portal</th>
        <th>Posted</th>
        <th>Apply</th>
    </tr>
        """
        
        for job in jobs:
            posted_time = job.get('job_posted_time', 'Recently')
            if isinstance(posted_time, str) and 'ago' not in posted_time:
                try:
                    posted_dt = datetime.fromisoformat(posted_time.replace('Z', '+00:00'))
                    hours_diff = (datetime.now() - posted_dt).total_seconds() / 3600
                    if hours_diff < 1:
                        posted_time = "Just now"
                    elif hours_diff < 24:
                        posted_time = f"{int(hours_diff)} hours ago"
                    else:
                        posted_time = f"{int(hours_diff/24)} days ago"
                except:
                    posted_time = "Recently"
            
            html += f"""
    <tr style="background-color:#f9f9f9;">
        <td><strong>{job.get('title', 'N/A')}</strong></td>
        <td>{job.get('company', 'N/A')}</td>
        <td>{job.get('location', 'N/A')}</td>
        <td>{job.get('experience', 'N/A')}</td>
        <td>{job.get('portal', 'N/A')}</td>
        <td>{posted_time}</td>
        <td><a href="{job.get('url', '#')}" style="background-color:#008CBA; color:white; padding:8px 12px; text-decoration:none; border-radius:4px;" target="_blank">Apply</a></td>
    </tr>
            """
        
        html += f"""
</table>
<p><strong>Total Jobs Found: {len(jobs)}</strong></p>
<p><em>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</em></p>
        """
        return html
    
    def send_email(self, jobs):
        """Send email via Formspree with JSON format"""
        if not jobs:
            print("No jobs to send")
            return False
        
        try:
            html_content = self.create_html_table(jobs)
            
            data = {
                'email': 'pushpakborse7124@gmail.com',
                'subject': f'DevOps Jobs Alert - {len(jobs)} New Opportunities',
                'message': html_content,
                '_format': 'html',
                '_template': 'table'
            }
            
            headers = {
                'Accept': 'application/json',
                'Content-Type': 'application/json'
            }
            
            response = requests.post(self.endpoint, json=data, headers=headers, timeout=10)
            
            if response.status_code == 200:
                print(f"Email sent successfully to {self.recipient}")
                return True
            else:
                print(f"Failed to send email. Status: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"Error sending email: {e}")
            return False