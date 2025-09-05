import datetime
import pywhatkit
from bs4 import BeautifulSoup
import requests
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")
wanted_fruits = ["Dragon", "Yeti", "Kitsune"]

response = requests.get("https://fruityblox.com/stock").text


soup = BeautifulSoup(response, "html.parser")
response_list = soup.find_all("h3", class_="font-medium")
current_stock = []
for item in response_list:
    current_stock.append(item.text.title())

print(current_stock)

for fruit in wanted_fruits:
    if fruit in current_stock:

        pywhatkit.sendwhatmsg_instantly(os.getenv("PHONE_NO"), f"{fruit} fruit in Stock!!")
        subject = f"{fruit} fruit in Stock!!"
        body = "Hurry Up."
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = email
        msg['To'] = email

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(email, password)
            server.send_message(msg)

        with open("logs.txt", "a") as file:
            file.write(f"{fruit} in stock at {datetime.datetime.now()}\n")
