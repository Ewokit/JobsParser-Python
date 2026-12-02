events = ["login_ok", "payment_fail", "login_ok", "timeout"]
alerts = ["payment_fail", "timeout"]
event_counts = {}
result = "No"
for tempo in events:
    if tempo in event_counts:
        event_counts[tempo] +=1
    else:
        event_counts[tempo] = 1
print(event_counts)

for status in event_counts:
    if status in alerts and event_counts[status] > 0:
        result = "Yes"
        #break
print(result)      