print("=== Campus Network Management Dashboard ===")
sample_events = [
    {"event": "successful_login", "user": "learner"},
    {"event": "failed_login", "user": "sample_user"},
    {"event": "failed_login", "user": "sample_user"},
]
summary = {}
for entry in sample_events:
    event_name = entry["event"]
    summary[event_name] = summary.get(event_name, 0) + 1
for event_name, count in sorted(summary.items()):
    print(event_name, ":", count)
print("Practice with authorized sample data only.")
