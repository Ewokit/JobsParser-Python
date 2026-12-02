status_code = 500
if status_code == 200:
    print("Test passed")
elif status_code == 404:
    print("Not found")
elif status_code == 500:
    print("Server down")
else:
    print("Unexpected response")