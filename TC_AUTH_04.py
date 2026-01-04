"""
TC_AUTH_04 - Verify Role-Based Access Control
Tests that student credentials cannot be used to login to admin portal.
Expected: System should detect incorrect role and reject login.
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# config
URL = "http://localhost:5173"
USERNAME = "101A"  # student room number used as admin username
PASSWORD = "room101A"  # student password
DELAY = 4  # seconds between actions


def run_test():
    print("\n=== TC_AUTH_04: Verify Role-Based Access Control ===\n")
    print("Expected Result: Admin login should FAIL with student credentials\n")
    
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
        
        # Step 3 - select ADMIN portal (but using student credentials)
        print("[3] Selecting Admin Portal (with student credentials)...")
        admin_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Admin Portal')]")
        ))
        admin_btn.click()
        time.sleep(DELAY)
        
        # Step 4 - enter student room number as username
        print("[4] Entering username (student room no.):", USERNAME)
        username_field = wait.until(EC.presence_of_element_located(
            (By.NAME, "username")
        ))
        username_field.send_keys(USERNAME)
        time.sleep(DELAY)
        
        # Step 5 - enter student password
        print("[5] Entering password (student password):", PASSWORD)
        pwd_field = driver.find_element(By.NAME, "password")
        pwd_field.send_keys(PASSWORD)
        time.sleep(DELAY)
        
        # Step 6 - click sign in
        print("[6] Clicking Sign In as Admin...")
        signin_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign In as Admin')]")
        signin_btn.click()
        
        # Step 7 - wait for error response
        print("[7] Waiting for error response...")
        time.sleep(DELAY)
        
        # check for error toast (this is what we EXPECT)
        try:
            error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
            toast_text = error_toast.text
            print("\n✅ TEST PASSED")
            print("   - Error toast detected:", toast_text)
            print("   - System correctly rejected student credentials on admin portal!")
            result = "PASS"
        except:
            # no error toast - check if it somehow logged in (bad!)
            if "/admin/dashboard" in driver.current_url:
                print("\n❌ TEST FAILED")
                print("   - Student logged into Admin portal!")
                print("   - Security issue: Role-based access control bypassed")
                result = "FAIL"
            else:
                # wait a bit more and check again
                time.sleep(DELAY)
                try:
                    error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
                    toast_text = error_toast.text
                    print("\n✅ TEST PASSED")
                    print("   - Error toast detected:", toast_text)
                    print("   - System correctly rejected student credentials on admin portal!")
                    result = "PASS"
                except:
                    print("\n❌ TEST FAILED")
                    print("   - No error message displayed")
                    print("   - Current URL:", driver.current_url)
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
