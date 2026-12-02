import requests
from bs4 import BeautifulSoup

url = "https://djinni.co/jobs/rss/?search_type=basic-search&primary_keyword=QA+Hardware+%2F+Embedded&primary_keyword=QA"
response = requests.get(url)
print("Status: ", response.status_code)
soup = BeautifulSoup(response.text, "xml")
resultSoup = soup.find_all("item")
print("Find: ", len(resultSoup))
count = 0
for item in resultSoup:
    title_tag = item.find("title")
    link_tag = item.find("link")
    if not title_tag or not link_tag:
        continue
    title = title_tag.text.strip()
    job_link = link_tag.text.strip()
    if "qa" in title.lower() or "qa" in job_link.lower():
        print(title)
        print(job_link)
        print("-"*30)
        count +=1
print(count)
# print(resultSoup)
# print(response)
# print(result)