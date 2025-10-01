import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import ssl

def send_email(sender_email, sender_password, recipient_email, subject, body):
    # Create message object
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject

    # Attach the text content to the email
    msg.attach(MIMEText(body, 'plain'))

    # Create secure connection using SSL
    context = ssl.create_default_context() 
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:  
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient_email, msg.as_string())

# Example usage
sender_email = "your_email@gmail.com" # Replace with your actual email address
sender_password = "your_password"  # Replace with your password 
recipient_email = "recipient_email@example.com" # Replace with the recipient's email address

subject = "Test Email from Python"
body = "This is a test email sent using Python."

send_email(sender_email, sender_password, recipient_email, subject, body) 