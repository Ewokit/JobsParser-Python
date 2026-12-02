events = ["login_ok", "payment_fail", "login_ok", "timeout"]
alerts = ["payment_fail", "timeout"]
event_counts = {}
result = "No"
def count_events(eventsName):
    counts = {}
    for tempo in eventsName:
        if tempo in counts:
            counts[tempo] +=1
        else:
            counts[tempo] = 1
    return counts 
event_counts = count_events(events)
print(event_counts)
for status in event_counts:
    if status in alerts and event_counts[status] > 0:
        result = "Yes"
        #break
print(result)  