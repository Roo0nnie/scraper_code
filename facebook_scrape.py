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

def facebook_login(driver):
    driver.get("https://www.facebook.com")
    time.sleep(2)
    
    email_input = driver.find_element(By.ID, "email")
    password_input = driver.find_element(By.ID, "pass")
    
    email_input.send_keys(EMAIL)
    password_input.send_keys(PASSWORD)
    password_input.send_keys(Keys.RETURN)
    
    time.sleep(5)

def download_images(driver, media_url):
    driver.get(media_url)
    time.sleep(5)
    
    for _ in range(10):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)
    
    images = driver.find_elements(By.TAG_NAME, "img")
    
    os.makedirs("facebook_memes", exist_ok=True)
    
    count = 0
    for img in images:
        src = img.get_attribute("src")
        if src and "scontent" in src:
            img_filename = f"facebook_memes/meme_{count}.jpg"
            urllib.request.urlretrieve(src, img_filename)
            print(f"Downloaded: {img_filename}")
            count += 1

    print(f"Total images downloaded: {count}")
    
if __name__ == "__main__":
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    try:
        facebook_login(driver)
        download_images(driver, "https://www.facebook.com/groups/608778776916936/media")
    finally:
        driver.quit()
