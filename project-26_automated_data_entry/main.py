
import pandas as pd
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException, TimeoutException

# Read Excel file
df = pd.read_excel("data.xlsx")

required_columns = ["Name", "Email", "Phone"]

# Validate Excel columns
if not all(column in df.columns for column in required_columns):
    raise ValueError("Excel file is missing required columns!")

if df.empty:
    raise ValueError("Excel file contains no records!")

# Prepare execution report
results = []

driver = None

try:
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    form_path = Path("form.html").resolve().as_uri()
    driver.get(form_path)

    print("Starting automated data entry...\n")

    for index, row in df.iterrows():

        name = str(row["Name"]).strip()
        email = str(row["Email"]).strip()
        phone = str(row["Phone"]).strip()

        # Check for missing data
        if not name or not email or not phone:
            print(f"Record {index + 1}: Skipped - Missing data")
            results.append({
                "Name": name,
                "Email": email,
                "Status": "Skipped - Missing data"
            })
            continue

        try:
            # Fill form
            driver.find_element(By.ID, "name").send_keys(name)
            driver.find_element(By.ID, "email").send_keys(email)
            driver.find_element(By.ID, "phone").send_keys(phone)

            # Clear previous success message
            driver.execute_script(
                "document.getElementById('message').textContent = '';"
            )

            # Submit
            driver.find_element(
                By.CSS_SELECTOR, "button[type='submit']"
            ).click()

            # Verify submission
            wait.until(
                EC.text_to_be_present_in_element(
                    (By.ID, "message"),
                    "Customer submitted successfully!"
                )
            )

            print(f"Record {index + 1}: {name} - Success")

            results.append({
                "Name": name,
                "Email": email,
                "Status": "Success"
            })

        except TimeoutException:
            print(f"Record {index + 1}: {name} - Timeout")
            results.append({
                "Name": name,
                "Email": email,
                "Status": "Failed - Timeout"
            })

        except WebDriverException as error:
            print(f"Record {index + 1}: {name} - Browser error")
            results.append({
                "Name": name,
                "Email": email,
                "Status": "Failed - Browser error"
            })

            break

finally:
    # Save execution report
    if results:
        report = pd.DataFrame(results)
        report.to_csv("execution_report.csv", index=False)
        print("\nExecution report saved!")

    if driver:
        driver.quit()

print("\nAutomation process completed!")
