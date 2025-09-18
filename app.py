


import requests
from bs4 import BeautifulSoup as bs
from urllib.parse import urljoin
import pandas as pd 


links ="https://www.tutorialsfreak.com/javascript/interview-questions"


# getting the website respone code 
page = requests.get(links)

# parsing the webpage content 
soup = bs(page.content, "html.parser")

# Extracting the text data from website (Python important question )
interviewque = soup.find_all("h3", class_ = "mb-0 fs-18 fw-500 label-color-7 pe-4")

textual_content = []

for i in interviewque:
    text_data = i.text
    textual_content.append(text_data)

# Extracting the active image url form the webpage
img_urls = soup.find_all("img")

image_source_url = []

base_url = "https://www.tutorialsfreak.com/javascript/interview-questions"  # Replace with scraped website's URL

for img in img_urls:
    src = img.get("src")
    if not src:
        continue
    # Skip data URIs
    if src.startswith("data:image"):
        continue
    # Handle relative URLs by joining base URL
    full_url = urljoin(base_url, src)
    # print(full_url)

    image_source_url.append(full_url)

# Extracting important links from the webpage 
imp_links = soup.find_all("a")

unwanted_paths = [
    "/terms-conditons",
    "/privacy-policy",
    "/about-us",
    "/contact-us",
    "/search",
    "/javascript",
    "/javascript/examples",
    "/javascript/interview-questions"
]

list_links_urls = []  # List to collect URLs

for a in imp_links:
    href = a.get("href")
    if not href:
        continue
    
    # Convert relative to absolute URL
    full_url = urljoin(base_url, href)
    
    # Check if path is unwanted, skip those links
    if href in unwanted_paths:
        continue

    list_links_urls.append(full_url)  # Add to list


# For saving these data, we use a python library pandas 

# 1. Saving all the Hyperlinks(absolute urls for external links)
hyperlinks = pd.DataFrame(list_links_urls, columns=["Hyperlinks(absolute urls)"])
hyperlinks.to_csv(r"A:\Web Scraping Project\\Hyperlinks.csv", index = True)

# 2. Saving all the Image Source Urls (absolute urls for images)
image_source = pd.DataFrame(image_source_url, columns=["Image Source Urls(absolute urls for images)"])
image_source.to_csv(r"A:\Web Scraping Project\\Imageurls.csv", index = True)

# 3. Saving all the textual content (python important questions)
text_data = pd.DataFrame(textual_content, columns=["Textual Content(Python Imp Question)"])
text_data.to_csv(r"A:\Web Scraping Project\\Textualcontent.csv", index = True)

