from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains
import time

if __name__ == '__main__':
    options = webdriver.ChromeOptions()
    #options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    driver.get("https://www.easycamp.com.tw/")
    time.sleep(1)

    menu = driver.find_element(By.CSS_SELECTOR, "li[data-menu='找營區'] > a.dropdown-toggle")
    ActionChains(driver).move_to_element(menu).perform()
    time.sleep(1)  # 等下拉選單展開

    # 4️⃣ 抓取 dropdown-menu 底下所有 <a>
    links = driver.find_elements(By.CSS_SELECTOR, "li[data-menu='找營區'] ul.dropdown-menu a")

    # 5️⃣ 遍歷，找出包含「新北市」的項目
    for link in links:
        text = link.text.strip()
        href = link.get_attribute("href")

        print(f"文字: {text} , 連結: {href}")
        driver.execute_script("window.open(arguments[0]);", href)
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(2)
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        time.sleep(1)

        # 6️⃣ 關閉瀏覽器
    driver.quit()
