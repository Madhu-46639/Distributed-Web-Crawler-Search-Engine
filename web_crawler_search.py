import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

visited = set()
index = {}

def crawl(url):

    if url in visited:
        return

    try:
        response = requests.get(url)
    except:
        return

    visited.add(url)

    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text().lower()
    words = text.split()

    for word in words:
        if word not in index:
            index[word] = []

        if url not in index[word]:
            index[word].append(url)

    for link in soup.find_all("a"):

        href = link.get("href")

        if href:
            next_url = urljoin(url, href)

            if next_url.startswith("http"):
                crawl(next_url)


def search(query):

    query = query.lower()

    if query in index:
        return index[query]

    return []


start_url = input("Enter website URL to crawl: ")

print("Crawling website...")
crawl(start_url)

print("Crawling complete")

while True:

    q = input("\nSearch word (type exit to stop): ")

    if q == "exit":
        break

    results = search(q)

    if results:
        print("Found in pages:")
        for r in results:
            print(r)
    else:
        print("No results found")
