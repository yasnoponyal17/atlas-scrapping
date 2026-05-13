import requests
from lxml import html
import csv
import time
from random import random

base_url = "https://atlas.herzen.spb.ru"

def get_teachers(page):
    url = f"https://atlas.herzen.spb.ru/teachers?page={page}"
    response = requests.get(url)
    tree = html.fromstring(response.content)
    teachers = []
    links = tree.xpath("//a")
    for link in links:
        href = link.get("href")
        if href and "/teachers/" in href:
            name = link.text_content().strip()
            if name:
                if href.startswith("http"):
                    profile_url = href
                else:
                    profile_url = base_url + href
                teachers.append({
                    "name": name,
                    "profile": profile_url
                })

    return teachers

def get_teacher_info(profile_url):
    response = requests.get(profile_url)
    tree = html.fromstring(response.content)

    email = ""
    phone = ""
    
    h1_tags = tree.xpath("//h1/text()")
    for text in h1_tags:
        text = text.strip()
        if "@" in text:
            email = text
        if "+" in text:
            phone = text

    return email, phone

all_data = []

for page in range(1, 2):
    print(f"Страница {page}")
    teachers = get_teachers(page)
    for teacher in teachers:
        try:
            email, phone = get_teacher_info(teacher["profile"])

            all_data.append({
                "ФИО": teacher["name"],
                "Почта": email,
                "Телефон": phone
            })

            time.sleep(random())

        except Exception as e:
            print("Ошибка:", e)


with open("teachers_lxml.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "ФИО",
            "Почта",
            "Телефон"
        ]
    )

    writer.writeheader()
    writer.writerows(all_data)

print("CSV успешно создан")