import streamlit as st
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# -------------------------------
# Streamlit Page Setup
# -------------------------------
st.set_page_config(page_title="Selenium QA Test Demo", page_icon="✅", layout="centered")

st.title("🧪 QA Test Automation Demo (Python + Selenium)")
st.write("""
This app demonstrates a simple Selenium automation task:
1. Opens a demo web form  
2. Fills in some text  
3. Submits the form  
4. Verifies if a success message appears
""")

# -------------------------------
# User Input
# -------------------------------
url = st.text_input(
    "Enter form demo URL:",
    value="https://www.selenium.dev/selenium/web/web-form.html",
    help="Provide a demo site link with a form to test."
)

text_to_fill = st.text_input("Enter text to fill:", "Hello Selenium!")
run_test = st.button("🚀 Run Automation Test")

# -------------------------------
# Function to Run Selenium Test
# -------------------------------
def run_selenium_test(site_url, text):
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    result_message = ""

    try:
        driver.get(site_url)
        time.sleep(2)

        # Fill form fields
        text_box = driver.find_element(By.NAME, "my-text")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button")

        text_box.send_keys(text)
        submit_button.click()

        time.sleep(2)

        # Capture message
        message = driver.find_element(By.ID, "message").text
        if "Received!" in message:
            result_message = "✅ Test passed! Success message received."
        else:
            result_message = f"⚠️ Test completed but unexpected message: {message}"

    except Exception as e:
        result_message = f"❌ Test failed: {e}"

    finally:
        driver.quit()

    return result_message

# -------------------------------
# Run Button Action
# -------------------------------
if run_test:
    with st.spinner("Running Selenium automation... Please wait ⏳"):
        result = run_selenium_test(url, text_to_fill)
        st.success(result if "✅" in result else result)
