import openpyxl

wb = openpyxl.Workbook()
ws = wb.active

# Header row
ws.append(["username", "password", "expected_result", "product_to_add"])

# Data rows
ws.append(["standard_user",   "secret_sauce", "success", "Sauce Labs Backpack"])
ws.append(["locked_out_user", "secret_sauce", "locked",  ""])
ws.append(["standard_user",   "wrong_pass",   "fail",    ""])
ws.append(["problem_user",    "secret_sauce", "success", "Sauce Labs Backpack"])
ws.append(["standard_user",   "secret_sauce", "success", "Sauce Labs Bike Light"])
ws.append(["hero_user", "hero","success" , "sauce labs bike light"])

wb.save("test_data/test_data.xlsx")
print("✅ test_data.xlsx created successfully!")