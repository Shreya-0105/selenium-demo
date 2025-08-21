#!/usr/bin/env python
# coding: utf-8

# In[2]:


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Step 1: Open target site
driver.get("https://demo.testfire.net/")
driver.maximize_window()
time.sleep(2)

# Step 2: Click on "Sign In"
sign_in = driver.find_element(By.LINK_TEXT, "Sign In")
sign_in.click()
time.sleep(2)

# Step 3: Fill credentials and log in (valid demo creds: admin / admin)
driver.find_element(By.ID, "uid").send_keys("admin")
driver.find_element(By.ID, "passw").send_keys("admin")
driver.find_element(By.NAME, "btnSubmit").click()
time.sleep(2)

# Step 4: Record 5 page navigations
pages_to_visit = [
    ("View Account Summary", "Account Summary"),
    ("View Account Details", "Account Details"),
    ("Transfer Funds", "Transfer Funds"),
    ("Online Statements", "Online Statements"),
    ("Edit Users", "Edit Users"),
    ("Sign Off", "Sign Off")
]

for link_text, desc in pages_to_visit:
    try:
        element = driver.find_element(By.LINK_TEXT, link_text)
        element.click()
        print(f"Visited: {desc} | URL: {driver.current_url}")
        time.sleep(2)
    except Exception as e:
        print(f"Could not visit {desc}: {e}")
        time.sleep(1)

driver.quit()


# In[ ]:




