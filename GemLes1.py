log_lines = [
    "2026-11-24 10:01:12 INFO auth_service User login succeeded",
    "2026-11-24 10:02:45 ERROR payment_service Card declined",
    "2026-11-24 10:03:10 WARN auth_service Slow token response",
    "2026-11-24 10:04:01 ERROR payment_service Gateway timeout",
    "2026-11-24 10:05:19 ERROR auth_service Invalid signature",
]
counts = {}
for tempo in log_lines:
    level = tempo.split()[2]
    if level in counts:
        counts[level] += 1
    else:
        counts[level] = 1
print(counts)