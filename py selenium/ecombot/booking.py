import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from pynput.keyboard import Key, Controller


def dismiss_password_popup():
    keyboard = Controller()
    time.sleep(2)  # wait for popup

    keyboard.press(Key.tab)
    keyboard.release(Key.tab)
    time.sleep(0.3)

    keyboard.press(Key.tab)
    keyboard.release(Key.tab)
    time.sleep(0.3)

    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
class Booking:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        chrome_options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2,
            "profile.password_manager_leak_detection_enabled": False,
        })
        chrome_options.add_argument("--disable-blink-features=PasswordLeakDetection")

        # Use a fresh user data directory to avoid saved password triggers
        chrome_options.add_argument(r"--user-data-dir=C:/Temp/selenium-profile")

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.driver.quit()

    def land(self):
        self.driver.get("https://www.saucedemo.com/")


    def login(self):
        username = self.driver.find_element(By.XPATH,'//*[@id="user-name"]')
        username.send_keys("standard_user")
        password = self.driver.find_element(By.XPATH, '//*[@id="password"]')
        password.send_keys("secret_sauce")
        login = self.driver.find_element(By.XPATH,'//*[@id="login-button"]')
        login.click()
        time.sleep(5)  

    def add_to_cart(self):
        item1 = self.driver.find_element(By.XPATH, '//*[@id="add-to-cart-sauce-labs-backpack"]')
        item1.click()
        item2 = self.driver.find_element(By.XPATH, '//*[@id="add-to-cart-sauce-labs-bike-light"]')
        item2.click()

    def cart(self):
        cart = self.driver.find_element(By.XPATH, '//*[@id="shopping_cart_container"]/a')
        cart.click()

    def del_checkout(self):
        del_item = self.driver.find_element(By.XPATH, '//*[@id="remove-sauce-labs-bike-light"]')
        del_item.click()
        checkout = self.driver.find_element(By.XPATH, '//*[@id="checkout"]')
        checkout.click()

    def checkout(self):
        fir_name = self.driver.find_element(By.XPATH, '//*[@id="first-name"]')
        fir_name.send_keys("NIKHIL")
        las_name = self.driver.find_element(By.XPATH, '//*[@id="last-name"]')
        las_name.send_keys("LOVES YOU")
        zip_code = self.driver.find_element(By.XPATH, '//*[@id="postal-code"]')
        zip_code.send_keys("123456")
        checkout = self.driver.find_element(By.XPATH, '//*[@id="continue"]')
        checkout.click()

    def finish(self):
        finish = self.driver.find_element(By.XPATH, '//*[@id="finish"]')
        finish.click()

    def home(self):
        home = self.driver.find_element(By.XPATH, '//*[@id="back-to-products"]')
        home.click()
