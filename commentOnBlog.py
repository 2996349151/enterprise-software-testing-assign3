# 0. Initialization
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

url = "https://ecommerce-playground.lambdatest.io/index.php?route=account/login"
driver = webdriver.Chrome()
account_email = "2996349151@qq.com"
account_password = "dzj20010518"
wait = WebDriverWait(driver, 10)

# 0.5. Login to the account
driver.get(url)

email_input = wait.until(EC.presence_of_element_located((By.ID, "input-email")))
password_input = driver.find_element(By.ID, "input-password")

email_input.send_keys(account_email)
password_input.send_keys(account_password)
time.sleep(3)
login_button = driver.find_element(By.CSS_SELECTOR, "input[value='Login']")
login_button.click()
time.sleep(3)

# 1. Navigate to blog and click on a blog post
blog_url = "https://ecommerce-playground.lambdatest.io/index.php?route=extension/maza/blog/home"
driver.get(blog_url)
time.sleep(3)
blog_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='blog']")
for link in blog_links:
    href = link.get_attribute('href')
    if href and 'article' in href and link.is_displayed():
        link.click()
        time.sleep(3)
        break
    
# 2. Add comment
comment_text = "This is a great blog post! Very informative and well written. Thank you for sharing this valuable content."

# Wait for the comment textarea to be present and scroll to it
comment_textarea = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#input-comment")))
driver.execute_script("arguments[0].scrollIntoView(true);", comment_textarea)
time.sleep(3)

# Clear and send keys without clicking first
comment_textarea.clear()
comment_textarea.send_keys(comment_text)
time.sleep(3)

# 3. Submit comment
submit_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#button-comment")))
driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
time.sleep(3)
submit_button.click()
time.sleep(3)

# 4. Verify comment is posted
if comment_text in driver.page_source:
    print("True")
    driver.quit()
    exit()
else:
    print("False")
    driver.quit()
    exit()
