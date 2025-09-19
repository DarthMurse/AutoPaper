from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import requests

options = webdriver.ChromeOptions()

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

driver.get("https://www.sciencedirect.com/science/article/pii/S2666603022000136")

# Login
inst_login = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Sign in")))
inst_login.click()

# Click your university
university = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='els_institution']")))
university.send_keys("Zhejiang University")

#textbox = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "stats-Global_Inst_Inst_signin_typeahead_")))
#textbox.send_keys("Zhejiang University")

wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "ps_nookie")))
cookies = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Accept all cookies")))
cookies.click()

school_link = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Zhejiang University of Technology")))
school_link.click()

school_username = wait.until(EC.presence_of_element_located((By.ID, "username")))
school_username.send_keys("12421105")
school_password = wait.until(EC.presence_of_element_located((By.ID, "password")))
school_password.send_keys("sb20011017")
school_sign_in = wait.until(EC.element_to_be_clickable((By.ID, "dl")))
school_sign_in.click()
