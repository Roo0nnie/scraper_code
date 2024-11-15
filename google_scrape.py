from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import urllib.request
import os

if not os.path.exists("google_4"):
    os.makedirs("google_4")

driver = webdriver.Chrome()
driver.get("https://www.google.com/search?sca_esv=639d025745a98286&sxsrf=ADLYWIJ4eiRbopCrsxyoQ01MQJi8hHFAbA:1731426926875&q=miriam+memes+of+election+during+2019+philippines&uds=ADvngMjcH0KdF7qGWtwTBrP0nt7dwYJ7P-tUL5lrstfaFJZlknyj-z00n3Z1d1STAPFzW5Yi-WIJlfgipA7gbDlVHmn4RPjxUEVMZpHDmFAHhPpvGL-Xk77MY08-DVnkAiYAK3txMQBW6vS19ys1RSqVS5icgLx6w3L6yf6eb8auJp_HWLKt898RIL8bvzFiV0ZmXjsteOzq&udm=2&sa=X&ved=2ahUKEwjW_7j3k9eJAxW9a_UHHaiRMXsQxKsJegQIChAB&ictx=0&biw=1366&bih=599&dpr=1")

time.sleep(2)

count = 0

for _ in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    
images = driver.find_elements(By.TAG_NAME, "img")

downloaded_images = set()

for img in images:
    src = img.get_attribute("src")
    if src and src.startswith("https") and src not in downloaded_images:
        img_filename = f"google_4/image_{count}.jpg"
        try:
            urllib.request.urlretrieve(src, img_filename)
            downloaded_images.add(src)
            print(f"Downloaded: {img_filename}")
            count += 1
        except Exception as e:
            print(f"Error downloading {src}: {e}")
            
print(f"Total images downloaded: {count}")

driver.quit()