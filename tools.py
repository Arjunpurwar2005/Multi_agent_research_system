from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os 
from rich import print
from dotenv import load_dotenv
load_dotenv()

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query:str)->str:
    """Search the web for recent and reliable information on a topic.Returns Titles,URLs and snippets"""
    results=tavily.search(query=query,max_results=5)
    out=[]
    for r in results["results"]:
        out.append( 
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content']}\n")
    return "\n------\n".join(out)
    # return results


@tool
def scrape_website(url: str) -> str:
    """
    Scrape essential text content from a website URL.
    Returns cleaned readable text from the webpage.
    """

    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0 Safari/537.36"
            )
        }

        response = requests.get(url, headers=headers, timeout=10)

        # Raise error if request failed
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary tags
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        # Extract visible text
        text = soup.get_text(separator=" ", strip=True)

        # Clean excessive spaces
        cleaned_text = " ".join(text.split())

        # Limit output size
        return cleaned_text[:3000]

    except Exception as e:
        return f"Error scraping website: {str(e)}"



