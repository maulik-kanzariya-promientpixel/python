import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg['From'] = "harshilhiranipatel007@gmail.com"
msg['To'] = input("enter whom to send mail : ")
msg['Subject'] = input("enter subject : ")
msg.set_content(input("enter content : "))

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo() # important for opening tls connection
    smtp.starttls()
    smtp.ehlo() #re-conforming connection
    smtp.login("harshilhiranipatel007@gmail.com", "hdicdjtksacybdpc")
    smtp.send_message(msg)

print("Email sent successfully!")
