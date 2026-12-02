def validate_input(activities):
    if not isinstance(activities, str):
        return None

    activities = activities.strip()

    if not activities:
        return None

    return activities