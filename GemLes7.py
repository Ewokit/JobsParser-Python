def count_errors_from_file(file_path, target_level="ERROR"):
    counts = {}
    try:
        with open(file_path, "r", encoding = "UTF-8") as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split()
                if len(parts) < 4:
                    continue
                level = parts[2]
                service = parts[3]
                if level == target_level:
                    counts[service] = counts.get(service, 0)+1
    except FileNotFoundError:
        print("File is not Found")
    return counts

result = count_errors_from_file("Service.log")
print(result)