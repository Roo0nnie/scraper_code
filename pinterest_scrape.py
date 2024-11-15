from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import urllib.request

EMAIL = ""
PASSWORD = ""

def pinterest_login(driver):
    """Log into Pinterest."""
    driver.get("https://www.pinterest.com/login/")
    time.sleep(2)
    
    email_input = driver.find_element(By.NAME, "id")
    password_input = driver.find_element(By.NAME, "password")
    
    email_input.send_keys(EMAIL)
    password_input.send_keys(PASSWORD)
    password_input.send_keys(Keys.RETURN)
    
    time.sleep(5)
    print("Logged in successfully.")

def download_images(driver, media_url):
    """Scrape images from the specified Pinterest page."""
    driver.get(media_url)
    time.sleep(5)
    
    for _ in range(30): 
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
    
    images = driver.find_elements(By.TAG_NAME, "img")
    
    os.makedirs("pinterest_memes", exist_ok=True)
    
    count = 0
    for img in images:
        src = img.get_attribute("src")
        if src and src.startswith("https"):
            img_filename = f"pinterest_memes/meme_{count}.jpg"
            try:
                urllib.request.urlretrieve(src, img_filename)
                print(f"Downloaded: {img_filename}")
                count += 1
            except Exception as e:
                print(f"Failed to download {src}: {e}")

    print(f"Total images downloaded: {count}")

if __name__ == "__main__":
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        pinterest_login(driver)
        download_images(driver, "https://www.pinterest.com/search/pins/?q=funny%20memes")
    finally:
        driver.quit()
