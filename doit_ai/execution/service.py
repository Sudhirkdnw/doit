import datetime

def execute_task(plan, intent):
    actions = []

    for step in plan:
        step = step.lower()

        if "reminder" in step:
            actions.append({
                "type": "SET_REMINDER",
                "time": intent.get("time"),
                "task": intent.get("task")
            })

        elif "alarm" in step:
            actions.append({
                "type": "SET_ALARM",
                "time": intent.get("time")
            })

        elif "notify" in step:
            actions.append({
                "type": "NOTIFICATION",
                "message": f"Time for {intent.get('task')}"
            })

        elif "calendar" in step:
            actions.append({
                "type": "CREATE_EVENT",
                "title": intent.get("task"),
                "time": intent.get("time")
            })

    return actions