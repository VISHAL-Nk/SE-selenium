"""
TC_RPT_03 - Verify Optional Feedback & Photo
Tests that report can be submitted without optional feedback and photo.
Expected: Report submits successfully with only mandatory fields
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# config
URL = "http://localhost:5173"
ROOM_NO = "102A"
PASSWORD = "room102A"
DELAY = 4  # seconds between actions

# report data - only mandatory fields
CLEANING_TYPE = "Room Cleaning"
# NO FEEDBACK
# NO IMAGE


def run_test():
    print("\n=== TC_RPT_03: Verify Optional Feedback & Photo ===\n")
    print("Expected: Report should submit successfully without feedback and photo\n")
    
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
        # ============ LOGIN PROCESS ============
        print("--- Login Process ---")
        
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
        
        # Step 3 - select student portal
        print("[3] Selecting Student Portal...")
        student_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Student Portal')]")
        ))
        student_btn.click()
        time.sleep(DELAY)
        
        # Step 4 - enter room number
        print("[4] Entering room number:", ROOM_NO)
        room_field = wait.until(EC.presence_of_element_located(
            (By.NAME, "roomNumber")
        ))
        room_field.send_keys(ROOM_NO)
        time.sleep(DELAY)
        
        # Step 5 - enter password
        print("[5] Entering password...")
        pwd_field = driver.find_element(By.NAME, "password")
        pwd_field.send_keys(PASSWORD)
        time.sleep(DELAY)
        
        # Step 6 - click sign in
        print("[6] Clicking Sign In...")
        signin_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign In')]")
        signin_btn.click()
        time.sleep(DELAY)
        
        # wait for dashboard
        wait.until(EC.url_contains("/student/dashboard"))
        print("[7] Logged in successfully!")
        time.sleep(DELAY)
        
        # ============ REPORT SUBMISSION (MANDATORY FIELDS ONLY) ============
        print("\n--- Report Submission (Mandatory Fields Only) ---")
        
        # Step 8 - navigate to submit cleaning page
        print("[8] Navigating to Submit Cleaning page...")
        driver.get(f"{URL}/student/submit-cleaning")
        time.sleep(DELAY)
        
        # Step 9 - select worker
        print("[9] Selecting worker...")
        worker_select = wait.until(EC.presence_of_element_located(
            (By.NAME, "workerId")
        ))
        time.sleep(2)
        
        worker_select.click()
        time.sleep(1)
        worker_options = driver.find_elements(By.TAG_NAME, "option")
        for option in worker_options:
            if option.text and option.text != "Choose a worker":
                option.click()
                print(f"   Selected worker: {option.text}")
                break
        time.sleep(DELAY)
        
        # Step 10 - select cleaning type
        print(f"[10] Selecting cleaning type: {CLEANING_TYPE}...")
        # find the parent div containing the cleaning type and click it
        cleaning_divs = driver.find_elements(By.XPATH, "//div[contains(@class, 'cursor-pointer') and contains(@class, 'rounded-xl')]")
        for div in cleaning_divs:
            if CLEANING_TYPE in div.text:
                div.click()
                print(f"   Selected: {CLEANING_TYPE}")
                break
        time.sleep(DELAY)
        
        # Step 11 - SKIP feedback (optional)
        print("[11] Skipping feedback (optional field)...")
        time.sleep(1)
        
        # Step 12 - SKIP image upload (optional)
        print("[12] Skipping image upload (optional field)...")
        time.sleep(1)
        
        # Step 13 - click submit
        print("[13] Clicking Submit Report...")
        submit_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Submit Report')]")
        submit_btn.click()
        time.sleep(DELAY)
        
        # Step 14 - check for success
        print("[14] Checking for success message...")
        time.sleep(DELAY)
        
        # check for success toast or success page
        try:
            success_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--success")
            toast_text = success_toast.text
            print("\n✅ TEST PASSED")
            print("   - Success toast:", toast_text)
            print("   - Report submitted without optional data!")
            result = "PASS"
        except:
            # check for success page with "Successfully Submitted!" text
            try:
                success_text = driver.find_element(By.XPATH, "//*[contains(text(), 'Successfully Submitted')]")
                print("\n✅ TEST PASSED")
                print("   - Success page displayed")
                print("   - Report submitted without optional data!")
                result = "PASS"
            except:
                # check for error
                try:
                    error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
                    print("\n❌ TEST FAILED")
                    print("   - Error toast:", error_toast.text)
                    print("   - System rejected submission without optional fields!")
                    result = "FAIL"
                except:
                    print("\n❌ TEST FAILED")
                    print("   - No success message detected")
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
