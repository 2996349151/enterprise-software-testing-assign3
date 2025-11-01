# 0. Initialization
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

url = "https://ecommerce-playground.lambdatest.io/index.php?route=checkout/checkout"
driver = webdriver.Chrome()
account_email = "2996349151@qq.com"
account_password = "dzj20010518"

wait = WebDriverWait(driver, 10)

# 0.5. Login to the account
login_url = "https://ecommerce-playground.lambdatest.io/index.php?route=account/login"
driver.get(login_url)

email_input = wait.until(EC.presence_of_element_located((By.ID, "input-email")))
password_input = driver.find_element(By.ID, "input-password")

email_input.send_keys(account_email)
password_input.send_keys(account_password)

time.sleep(3)
login_button = driver.find_element(By.CSS_SELECTOR, "input[value='Login']")
login_button.click()

# 1. Navigate to checkout page
driver.get(url)
time.sleep(3)

# 2. Click "new address" radio button to show the form
new_address_label = driver.find_element(By.CSS_SELECTOR, "label[for='input-payment-address-new']")
new_address_label.click()
time.sleep(3)

# 3. Fill new address form
first_name = driver.find_element(By.CSS_SELECTOR, "#input-payment-firstname")
last_name = driver.find_element(By.CSS_SELECTOR, "#input-payment-lastname")
address_1 = driver.find_element(By.CSS_SELECTOR, "#input-payment-address-1")
city = driver.find_element(By.CSS_SELECTOR, "#input-payment-city")
postcode = driver.find_element(By.CSS_SELECTOR, "#input-payment-postcode")

first_name.send_keys("John")
last_name.send_keys("Doe")
address_1.send_keys("123 Main Street")
city.send_keys("Sydney")
postcode.send_keys("2000")

country_dropdown = Select(driver.find_element(By.CSS_SELECTOR, "#input-payment-country"))
country_dropdown.select_by_visible_text("Australia")

# 4. Add order comment
comment_field = driver.find_element(By.CSS_SELECTOR, "#input-comment")
comment_field.send_keys("Please deliver carefully. Thank you!")

# 5. Agree to terms
agree_label = driver.find_element(By.CSS_SELECTOR, "label[for='input-agree']")
agree_label.click()
time.sleep(3)

# 6. Continue to next step
continue_button = driver.find_element(By.CSS_SELECTOR, "#button-save")
continue_button.click()
time.sleep(3)

# 7. Confirm order
confirm_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#button-confirm")))
confirm_button.click()
time.sleep(3)

# 8. Navigate to order history
order_history_url = "https://ecommerce-playground.lambdatest.io/index.php?route=account/order"
driver.get(order_history_url)
time.sleep(3)

# 9. Click on the latest order
latest_order_link = driver.find_element(By.CSS_SELECTOR, ".table tbody tr:first-child .btn-info")
latest_order_link.click()
time.sleep(3)

# 10. Verify order details
if "John Doe" in driver.page_source and "123 Main Street" in driver.page_source and "Please deliver carefully. Thank you!" in driver.page_source:
    print("True")
    driver.quit()
    exit()
else:
    print("False")
    driver.quit()
    exit()
