from datetime import datetime


def validate_task_title(title):
    # Title must be text with at least one non-space character
    if isinstance(title, str) and len(title.strip()) > 0:
        return True
    print("Error: Title cannot be empty.")
    return False


def validate_task_description(description):
    # Description must be text with at least one non-space character
    if isinstance(description, str) and len(description.strip()) > 0:
        return True
    print("Error: Description cannot be empty.")
    return False


def validate_due_date(due_date):
    # Due date must be a real date written as YYYY-MM-DD
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False