raw_logs = [
    "2026-11-28 09:01:00 INFO auth_service User logged in",
    "",
    "2026-11-28 09:02:10 ERROR payment_service Card declined",
    "2026-11-28 09:03:00 WARN billing_service",
    "2026-11-28 09:04:15 ERROR auth_service Token expired",
    "2026-11-28 09:05:20 ERROR payment_service Timeout",
]

def count_events_safe(lines, target_level="ERROR"):
    counts = {}
    for lists in lines:
        parts = lists.split()
        if len(parts) < 4:
            continue
        level = parts[2]
        service = parts[3]
        if level == target_level:
            counts[service] = counts.get(service, 0) + 1
    return counts

print(count_events_safe(raw_logs))