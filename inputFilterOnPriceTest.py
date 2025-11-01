# 0. Initialization
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re

url = "https://ecommerce-playground.lambdatest.io/index.php?route=product/search&search="
driver = webdriver.Chrome()

# 1. Navigate to the search page
driver.get(url)
wait = WebDriverWait(driver, 3)

# 2. Input price range in the price filter
price_filter_section = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".mz-filter-group.price")))

target_min_price = "200"
target_max_price = "400"
min_price_input = driver.find_element(By.CSS_SELECTOR, "input[name='mz_fp[min]']")
max_price_input = driver.find_element(By.CSS_SELECTOR, "input[name='mz_fp[max]']")

driver.execute_script("arguments[0].value = arguments[1];", min_price_input, target_min_price)
driver.execute_script("arguments[0].value = arguments[1];", max_price_input, target_max_price)
driver.execute_script("arguments[0].dispatchEvent(new Event('change', {bubbles: true}));", max_price_input)

time.sleep(10)

# 3. Verify the prices of all products are in range
price_elements = driver.find_elements(By.CSS_SELECTOR, ".price .price-new")

target_min = float(target_min_price)
target_max = float(target_max_price)

for price_elem in price_elements:
    price_text = price_elem.text.strip()
    price_match = re.search(r'\$(\d+\.?\d*)', price_text)
    if price_match:
        price_value = float(price_match.group(1))
        if target_min <= price_value <= target_max:
            continue
        else:
            print("False")
            driver.quit()
            exit()

print("True")
driver.quit()
exit()