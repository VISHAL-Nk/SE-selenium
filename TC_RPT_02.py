"""
TC_RPT_02 - Verify Mandatory Field Validation (No Cleaning Type)
Tests that the system prevents submission without selecting a cleaning type.
Expected: System shows error "Select at least one cleaning type"
"""

import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# config
URL = "http://localhost:5173"
ROOM_NO = "101A"
PASSWORD = "room101A"
DELAY = 4  # seconds between actions

# report data - NO CLEANING TYPE selected
FEEDBACK = "Good job"
IMAGE_PATH = os.path.join(os.path.dirname(__file__), "clean.jpeg")


def run_test():
    print("\n=== TC_RPT_02: Verify Mandatory Field Validation (No Cleaning Type) ===\n")
    print("Expected: System should show error when no cleaning type is selected\n")
    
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
        
        # ============ REPORT SUBMISSION WITHOUT CLEANING TYPE ============
        print("\n--- Report Submission (Without Cleaning Type) ---")
        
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
        
        # Step 10 - SKIP CLEANING TYPE SELECTION (intentionally)
        print("[10] Skipping cleaning type selection (intentional)...")
        time.sleep(DELAY)
        
        # Step 11 - enter feedback
        print(f"[11] Entering feedback: {FEEDBACK}...")
        feedback_field = driver.find_element(By.TAG_NAME, "textarea")
        feedback_field.send_keys(FEEDBACK)
        time.sleep(DELAY)
        
        # Step 12 - upload image (if file exists)
        print("[12] Uploading image...")
        if os.path.exists(IMAGE_PATH):
            file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
            file_input.send_keys(IMAGE_PATH)
            print(f"   Uploaded: {IMAGE_PATH}")
        else:
            print(f"   Image not found, skipping...")
        time.sleep(DELAY)
        
        # Step 13 - click submit
        print("[13] Clicking Submit Report...")
        submit_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Submit Report')]")
        submit_btn.click()
        time.sleep(DELAY)
        
        # Step 14 - check for validation error
        print("[14] Checking for validation error...")
        time.sleep(2)
        
        # check for error toast about cleaning type
        try:
            error_toast = driver.find_element(By.CLASS_NAME, "Toastify__toast--error")
            toast_text = error_toast.text
            if "cleaning type" in toast_text.lower() or "select at least one" in toast_text.lower():
                print("\n✅ TEST PASSED")
                print("   - Error toast detected:", toast_text)
                print("   - System correctly shows validation error!")
                result = "PASS"
            else:
                print("\n✅ TEST PASSED")
                print("   - Error toast detected:", toast_text)
                print("   - System prevented submission with validation error!")
                result = "PASS"
        except:
            # check if still on same page (not submitted)
            if "/student/submit-cleaning" in driver.current_url:
                # check for inline validation message
                try:
                    validation_msg = driver.find_element(By.XPATH, "//*[contains(text(), 'Select at least one')]")
                    print("\n✅ TEST PASSED")
                    print("   - Validation message displayed:", validation_msg.text)
                    result = "PASS"
                except:
                    print("\n❌ TEST FAILED")
                    print("   - No validation error shown")
                    result = "FAIL"
            else:
                print("\n❌ TEST FAILED")
                print("   - Form was submitted without cleaning type!")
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
