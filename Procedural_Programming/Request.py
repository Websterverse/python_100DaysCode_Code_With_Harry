#The requests module in Python is a popular library used to send HTTP requests (like GET, POST) to websites and APIs.

# 🔹 What it is used for
# Fetch data from websites
# Work with APIs
# Send data to servers
# Download files
# 🔹 Install it first

# requests is not built-in, so install it:

# pip install requests

# Basic Example (GET request)
# import requests

# response = requests.get("https://api.github.com")

# print(response.status_code)
# print(response.text)

# 🔹 Common Methods
# 1️⃣ GET (fetch data)
# import requests

# res = requests.get("https://jsonplaceholder.typicode.com/posts")
# print(res.json())

# 2️⃣ POST (send data)
# import requests

# data = {"username": "rohan", "password": "1234"}

# res = requests.post("https://httpbin.org/post", data=data)
# print(res.json())

# 3️⃣ Add headers
# headers = {"User-Agent": "my-app"}

# res = requests.get("https://example.com", headers=headers)

# 4️⃣ Query parameters
# params = {"q": "python"}

# res = requests.get("https://www.google.com/search", params=params)
# 🔹 Important attributes
# res.status_code   # 200, 404, etc.
# res.text          # HTML/text response
# res.json()        # JSON response (dict)
# res.headers       # response headers

# 🔹 Handling errors
# import requests

# try:
#     res = requests.get("https://api.github.com")
#     res.raise_for_status()
# except requests.exceptions.RequestException as e:
#     print("Error:", e)

# 🔹 Download a file
# import requests

# url = "https://example.com/image.jpg"

# res = requests.get(url)

# with open("image.jpg", "wb") as f:
#     f.write(res.content)

# 🔹 Why use requests?
# Much easier than built-in modules like urllib
# Clean and readable syntax
# Widely used in real-world projects




# import requests
# from bs4 import BeautifulSoup

# url = "https://quotes.toscrape.com"

# res = requests.get(url)
# soup = BeautifulSoup(res.text, "html.parser")

# quotes = soup.find_all("span", class_="text")

# for q in quotes:
#     print(q.text)


import requests
from bs4 import BeautifulSoup

url = "https://myanimelist.net/topanime.php"

headers = {
    "User-Agent": "Mozilla/5.0"
}

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

anime = soup.find_all("h3", class_="anime_ranking_h3")

for i, a in enumerate(anime[:10], start=1):
    print(f"{i}. {a.text.strip()}")


# 🔹 Why use both together?    

# | Task             | Module          |
# | ---------------- | --------------- |
# | Download webpage | `requests`      |
# | Parse HTML       | `BeautifulSoup` |


# 🔹 Important Notes ⚠️
# Not all websites allow scraping
# Some sites use JavaScript → may need tools like Selenium
# Always check website’s terms


#🔹 Common Methods in BeautifulSoup
# | Method       | Use           |
# | ------------ | ------------- |
# | `find()`     | First match   |
# | `find_all()` | All matches   |
# | `.text`      | Get text      |
# | `.get()`     | Get attribute |
# | `.select()`  | CSS selectors |
