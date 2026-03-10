def set_reminder(params):

    time = params.get("TIME", "unknown")

    return f"AURA reminder set for {time}"