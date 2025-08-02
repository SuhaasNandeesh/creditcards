from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import json
import os

def scrape_and_save_hdfc_cards():
    """
    Scrapes HDFC Bank credit card details and saves them to a JSON file.
    """
    url = "https://www.hdfcbank.com/personal/pay/cards/credit-cards"
    output_dir = "data"
    output_filepath = os.path.join(output_dir, "hdfc_credit_cards.json")

    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    driver = None
    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        print("Waiting for page to load...")
        time.sleep(10)

        page_source = driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')

        all_cards_data = []

        # Find all card containers
        card_containers = soup.select('div.cardWrapper')

        if not card_containers:
            print("Could not find any card containers with the selector 'div.cardWrapper'.")
            return

        print(f"Found {len(card_containers)} card containers. Extracting details...")

        for card in card_containers:
            card_data = {}

            # Extract card name
            name_element = card.select_one('span.card-name')
            if name_element:
                name = name_element.get_text(strip=True)
                card_data['name'] = ' '.join(name.split())
            else:
                continue

            # Extract description
            desc_element = card.select_one('div.card-des')
            if desc_element:
                card_data['description'] = desc_element.get_text(strip=True)

            # Extract image URL
            img_element = card.select_one('img.img-responsive')
            if img_element and img_element.has_attr('src'):
                img_src = img_element['src']
                if img_src.startswith('/'):
                    img_src = f"https://www.hdfcbank.com{img_src}"
                card_data['image_url'] = img_src

            # Extract features
            features_list = []
            feature_elements = card.select('div.offer-dtl ul li')
            for feature in feature_elements:
                features_list.append(feature.get_text(strip=True))
            card_data['features'] = features_list

            # Extract "Know More" URL
            know_more_element = card.find('a', string=lambda t: t and 'know more' in t.lower())
            if know_more_element and know_more_element.has_attr('href'):
                know_more_href = know_more_element['href']
                if know_more_href.startswith('/'):
                    know_more_href = f"https://www.hdfcbank.com{know_more_href}"
                card_data['know_more_url'] = know_more_href

            # Avoid duplicates
            if card_data not in all_cards_data:
                 all_cards_data.append(card_data)

        # Save data to JSON file
        with open(output_filepath, 'w', encoding='utf-8') as f:
            json.dump(all_cards_data, f, ensure_ascii=False, indent=4)

        print(f"\nSuccessfully extracted data for {len(all_cards_data)} cards and saved to {output_filepath}")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    scrape_and_save_hdfc_cards()
