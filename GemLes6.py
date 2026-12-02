log_lines = [
    "2026-12-01 09:00:01 INFO auth_service User_login_ok",
    "2026-12-01 09:00:10 ERROR payment_service Card_declined",
    "",
    "2026-12-01 09:00:18 ERROR payment_service Card_declined",
    "2026-12-01 09:00:25 ERROR payment_service Timeout",
    "2026-12-01 09:00:30 WARN auth_service Slow_token",
    "2026-12-01 09:00:40 ERROR auth_service",
]

def collect_error_reasons(lines, target_level="ERROR"):
    counts = {}
    for lists in lines:
        parts = lists.split()
        if len(parts) < 5:
            continue
        level = parts[2]
        service = parts[3]
        reason = parts[4]
        if level != target_level:
            continue
        if service not in counts:
            counts[service] = set()
        counts[service].add(reason)
    return counts
result = collect_error_reasons(log_lines)
print(result)