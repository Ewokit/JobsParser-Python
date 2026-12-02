log_lines = [
    "2026-11-27 09:10:01 INFO auth_service Login succeeded",
    "2026-11-27 09:10:05 ERROR payment_service Card declined",
    "2026-11-27 09:10:12 ERROR auth_service Token expired",
    "2026-11-27 09:10:19 WARN payment_service High latency",
    "2026-11-27 09:10:25 ERROR payment_service Gateway timeout",
]

def count_service_errors(log_lines, target_level="ERROR"):
    service_counts = {}
    for line in log_lines:
        parts = line.split()
        level = parts[2]
        service = parts[3]
        if level == target_level:
            service_counts[service] = service_counts.get(service, 0) + 1
    return service_counts
result = count_service_errors(log_lines)
print(result)