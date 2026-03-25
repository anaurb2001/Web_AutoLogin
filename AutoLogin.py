from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/login")
    print("Pagina s-a deschis")

    utilizator = driver.find_element(By.ID, "username")
    parola = driver.find_element(By.ID, "password")
    login = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    utilizator.send_keys("tomsmith")
    parola.send_keys("SuperSecretPassword!")

    time.sleep(1)
    login.click()

    if "secure" in driver.current_url:
        print("TEST REUSIT")
    else:
        print("TEST Esuat")

except Exception as e:
    print(f"A aparut o erare: {e}")

finally:
    time.sleep(30)
    driver.close()