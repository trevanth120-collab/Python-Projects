import requests
from bs4 import BeautifulSoup
import csv


def scrape_website():
    url = input("Enter website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        print("Please enter a valid URL starting with http:// or https://")
        return

    try:
        print("\nConnecting to website...")

        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No title found"

        description_tag = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        description = (
            description_tag.get("content", "No description found")
            if description_tag else "No description found"
        )

        headings = [
            heading.get_text(" ", strip=True)
            for heading in soup.find_all(["h1", "h2", "h3"])
        ]

        print("\n===== WEBSITE INFORMATION =====")
        print(f"Website: {url}")
        print(f"Title: {title}")
        print(f"Description: {description}")

        print("\n===== HEADINGS =====")

        if headings:
            for index, heading in enumerate(headings, start=1):
                print(f"{index}. {heading}")
        else:
            print("No headings found.")

        save_to_csv(url, title, description, headings)

    except requests.exceptions.RequestException as error:
        print(f"\nWebsite connection error: {error}")

    except Exception as error:
        print(f"\nUnexpected error: {error}")


def save_to_csv(url, title, description, headings):
    with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Website", "Title", "Description", "Headings"])

        writer.writerow([
            url,
            title,
            description,
            " | ".join(headings)
        ])

    print("\nData saved successfully to scraped_data.csv")


def main():
    print("=" * 40)
    print("       PYTHON WEB SCRAPER")
    print("=" * 40)

    scrape_website()


if __name__ == "__main__":
    main()