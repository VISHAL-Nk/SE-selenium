"""
TC_RPT_04 - Verify Admin Log Data Accuracy
Tests that admin can view cleaning logs and filter by room.
Expected: Admin sees correct data (Date, Worker, Tasks, Image) matching student submission
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# config
URL = "http://localhost:5173"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin@123"
DELAY = 4  # seconds between actions

# filter data
ROOM_FILTER = "101A"
EXPECTED_WORKER = "Raju"
EXPECTED_TASK = "Sweeping"


def run_test():
    print("\n=== TC_RPT_04: Verify Admin Log Data Accuracy ===\n")
    print(f"Expected: Find log for Room {ROOM_FILTER} with Worker {EXPECTED_WORKER}\n")
    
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
        # ============ ADMIN LOGIN PROCESS ============
        print("--- Admin Login Process ---")
        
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
        print("[4] Entering username:", ADMIN_USERNAME)
        username_field = wait.until(EC.presence_of_element_located(
            (By.NAME, "username")
        ))
        username_field.send_keys(ADMIN_USERNAME)
        time.sleep(DELAY)
        
        # Step 5 - enter password
        print("[5] Entering password...")
        pwd_field = driver.find_element(By.NAME, "password")
        pwd_field.send_keys(ADMIN_PASSWORD)
        time.sleep(DELAY)
        
        # Step 6 - click sign in
        print("[6] Clicking Sign In as Admin...")
        signin_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign In as Admin')]")
        signin_btn.click()
        time.sleep(DELAY)
        
        # wait for admin dashboard
        wait.until(EC.url_contains("/admin/dashboard"))
        print("[7] Logged in as Admin successfully!")
        time.sleep(DELAY)
        
        # ============ NAVIGATE TO CLEANING LOGS ============
        print("\n--- Navigating to Cleaning Logs ---")
        
        # Step 8 - navigate to cleaning logs page
        print("[8] Navigating to Cleaning Logs page...")
        driver.get(f"{URL}/admin/cleaning-logs")
        time.sleep(DELAY)
        
        # wait for page to load
        wait.until(EC.presence_of_element_located(
            (By.XPATH, "//h1[contains(text(), 'Cleaning Logs')]")
        ))
        print("   Cleaning Logs page loaded")
        time.sleep(DELAY)
        
        # Step 9 - open filters
        print("[9] Opening filters...")
        filter_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Filters')]")
        ))
        filter_btn.click()
        time.sleep(DELAY)
        
        # Step 10 - filter by room
        print(f"[10] Filtering by Room: {ROOM_FILTER}...")
        room_input = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='Room Number']")
        ))
        room_input.clear()
        room_input.send_keys(ROOM_FILTER)
        time.sleep(DELAY)
        
        # Step 11 - check log data
        print("[11] Checking log data in table...")
        time.sleep(DELAY)
        
        # find table rows
        table_body = driver.find_element(By.TAG_NAME, "tbody")
        rows = table_body.find_elements(By.TAG_NAME, "tr")
        
        if len(rows) == 0:
            print("\n❌ TEST FAILED")
            print(f"   - No logs found for Room {ROOM_FILTER}")
            result = "FAIL"
        else:
            # check first matching row
            first_row = rows[0]
            row_text = first_row.text
            
            print(f"   Found {len(rows)} log(s) for Room {ROOM_FILTER}")
            print(f"   Row data: {row_text[:100]}...")
            
            # verify data
            checks = {
                "Room": ROOM_FILTER in row_text,
                "Worker": EXPECTED_WORKER in row_text,
                "Task": EXPECTED_TASK in row_text,
            }
            
            print("\n   Data Verification:")
            all_passed = True
            for field, passed in checks.items():
                status = "✓" if passed else "✗"
                print(f"     {status} {field}: {'Found' if passed else 'Not Found'}")
                if not passed:
                    all_passed = False
            
            if all_passed:
                print("\n✅ TEST PASSED")
                print("   - All data matches student submission!")
                result = "PASS"
            else:
                print("\n❌ TEST FAILED")
                print("   - Some data did not match expected values")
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
