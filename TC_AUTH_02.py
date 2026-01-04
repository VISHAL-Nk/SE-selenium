"""
TC_AUTH_02 - Admin Login Test
Tests the admin authentication flow for the hostel management system.
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# config
URL = "http://localhost:5173"
USERNAME = "admin"
PASSWORD = "admin@123"
DELAY = 4  # seconds between actions


def run_test():
    print("\n=== TC_AUTH_02: Admin Login Test ===\n")
    
    # setup browser
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--start-maximized")
    options.page_load_strategy = 'eager'
    
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)
    result = "FAIL"
    
    try:
        # Step 1 - open main page
        print("[1] Opening main page...")
        driver.get(URL)
        time.sleep(DELAY)
        
        # Step 2 - click login button in header
        print("[2] Clicking 'Login to Portal' button...")
        login_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Login to Portal')]")
        ))
        login_btn.click()
        time.sleep(DELAY)
        
        # Step 3 - select admin portal
        print("[3] Selecting Admin Portal...")
        admin_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Admin Portal')]")
        ))
        admin_btn.click()
        time.sleep(DELAY)
        
        # Step 4 - enter username
        print("[4] Entering username:", USERNAME)
        username_field = wait.until(EC.presence_of_element_located(
            (By.NAME, "username")
        ))
        username_field.send_keys(USERNAME)
        time.sleep(DELAY)
        
        # Step 5 - enter password
        print("[5] Entering password...")
        pwd_field = driver.find_element(By.NAME, "password")
        pwd_field.send_keys(PASSWORD)
        time.sleep(DELAY)
        
        # Step 6 - click sign in
        print("[6] Clicking Sign In as Admin...")
        signin_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign In as Admin')]")
        signin_btn.click()
        
        # Step 7 - wait for response (either success or error toast)
        print("[7] Waiting for login response...")
        time.sleep(DELAY)
        
        # check for error toast first
        try:
            error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
            toast_text = error_toast.text
            print("\n❌ TEST FAILED")
            print("   - Error toast appeared:", toast_text)
            print("   - Invalid credentials or login error")
            result = "FAIL"
        except:
            # no error toast, check for dashboard redirect
            try:
                wait.until(EC.url_contains("/admin/dashboard"))
                time.sleep(2)
                
                print("\n✅ TEST PASSED")
                print("   - URL:", driver.current_url)
                print("   - Successfully redirected to Admin Dashboard")
                print("   - Login Successful!")
                result = "PASS"
                
            except:
                # check one more time for error toast
                try:
                    error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
                    toast_text = error_toast.text
                    print("\n❌ TEST FAILED")
                    print("   - Error toast appeared:", toast_text)
                except:
                    print("\n❌ TEST FAILED")
                    print("   - Current URL:", driver.current_url)
                    print("   - Did not reach Admin Dashboard")
                result = "FAIL"
        
    except Exception as e:
        print(f"\n❌ TEST FAILED - Error: {e}")
        result = "FAIL"
        
    finally:
        time.sleep(2)
        try:
            driver.quit()
        except:
            pass
        print("\nBrowser closed.")
    
    return result


if __name__ == "__main__":
    result = run_test()
    print(f"\nFinal Result: {result}")
