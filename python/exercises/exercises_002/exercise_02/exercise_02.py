def classify_status(code):
    code_message = ""
    if code > 599:
        code_message = "unknown"
    elif code >= 500:
        code_message = "server error"
    elif code >= 400:
        code_message = "client error"
    elif code >= 300:
        code_message = "redirect"
    elif code >= 200:
        code_message = "success"
    else:
        code_message = "unknown"
    return code_message  
      
list_of_codes = [200, 301, 404, 200, 503, 500, 201, 999]

for code in list_of_codes:
    print(f"{code}: {classify_status(code)}")

checks = 0
success = 0
errors = 0

for code in list_of_codes:
    checks += 1
    label = classify_status(code)
    if label == "success":
        success += 1
    elif label == "client error" or classify_status(code) == "server error":
        errors += 1

error_rate = round((errors / checks * 100), 1)
print(f"""Checks: {checks}\nSuccessful: {success}
Errors: {errors}\nError rate: {error_rate}%""")
if error_rate > 25:
    print(f"ALERT: error rate above 25%")