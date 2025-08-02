import unittest
import os
import json
import sys

# Add the src directory to the Python path to allow for package imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.scraping.hdfc_scraper import scrape_and_save_hdfc_cards

class TestHdfcScraper(unittest.TestCase):
    """
    Test suite for the HDFC credit card scraper.
    """

    def setUp(self):
        """
        Set up for the test. This method is called before each test function.
        """
        self.output_dir = "data"
        self.output_filepath = os.path.join(self.output_dir, "hdfc_credit_cards.json")
        # Clean up any previous test runs
        if os.path.exists(self.output_filepath):
            os.remove(self.output_filepath)
        if os.path.exists(self.output_dir) and not os.listdir(self.output_dir):
            os.rmdir(self.output_dir)

    def tearDown(self):
        """
        Tear down after the test. This method is called after each test function.
        """
        # Clean up created files
        if os.path.exists(self.output_filepath):
            os.remove(self.output_filepath)
        if os.path.exists(self.output_dir) and not os.listdir(self.output_dir):
            os.rmdir(self.output_dir)

    def test_scrape_and_save_hdfc_cards(self):
        """
        Tests the entire scraping and saving process.
        """
        # 1. Run the scraper function
        scrape_and_save_hdfc_cards()

        # 2. Check if the output file was created
        self.assertTrue(os.path.exists(self.output_filepath), f"Output file not found at: {self.output_filepath}")

        # 3. Check if the file is not empty
        self.assertGreater(os.path.getsize(self.output_filepath), 0, "Output file is empty.")

        # 4. Check the JSON content
        with open(self.output_filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 5. Check if the data is a list and not empty
        self.assertIsInstance(data, list, "JSON content is not a list.")
        self.assertGreater(len(data), 0, "No cards were scraped.")

        # 6. Check the structure of each card's data
        required_keys = ["name", "description", "image_url", "features", "know_more_url"]
        for card in data:
            self.assertIsInstance(card, dict, "Card data is not a dictionary.")
            for key in required_keys:
                self.assertIn(key, card, f"Required key '{key}' not found in card data: {card.get('name')}")
            # Also check that the 'features' key points to a list
            self.assertIsInstance(card['features'], list, f"'features' should be a list for card: {card.get('name')}")

if __name__ == '__main__':
    unittest.main()
