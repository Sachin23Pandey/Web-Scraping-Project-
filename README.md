

# 🕸️ Web Scraping Using Python (BeautifulSoup)

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![BeautifulSoup](https://img.shields.io/badge/Library-BeautifulSoup-green)
![Requests](https://img.shields.io/badge/Library-Requests-yellow)
![Pandas](https://img.shields.io/badge/Library-Pandas-orange)

## 📖 Introduction: What is Web Scraping?
#### Web scraping is a technique to automatically access and extract large amounts of information from a website, which can save a huge amount of time and effort.

In this project, we scrape the `Tutorial Freak` website to extract Textual Content(Python interview questions), image URLs, and external links.  
👉 Check out the [Website](https://www.tutorialsfreak.com/python-tutorial/interview-questions "Tutorial Freak")

### Prerequisites 
1. Python 3.6+
2. ```install BeautifulSoup pip install beautifulsoup4```
3. ```install Requests pip install requests```
4. ```install Pandas pip install pandas ```

### Process of Web Scraping 
1. Importing the required libraries
2. Specifying the URL containing the dataset and passing it to requests.get() to get the HTML content of the page.
3. Using BeautifulSoup to parse the HTML content
4. Extracting the required information from the data
5. Saving the pandas dataframe as a CSV files

### Project Description 

This project involves web scraping the website Tutorials Freak, a platform offering programming tutorials and many more. The core functionality of the project is to extract useful data from this website's webpages.

🔑 Specifically, the scraper extracts three key types of data:

➡️ 1. Textual content focusing on important Python interview questions listed on the site.
➡️ 2. Absolute URLs of all images present on the webpage.
➡️ 3. Absolute URLs of all external hyperlinks referenced on the webpage.

After extraction, the data is organized and stored separately into three CSV files named 
1. `Textualcontent.csv`
2. `Imageurls.csv`
3. `Hyperlinks.csv`

### Contributing and Feedback 

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit a pull request.

📬 You can reach me at:  
- [GitHub](https://github.com/Sachin23Pandey)  
- [LinkedIn](https://www.linkedin.com/in/sachin-pandey-9455a7262/) 