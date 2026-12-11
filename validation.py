from datetime import datetime


def validate_task_title(title):
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be only spaces.")
    if len(title) > 100:
        raise ValueError("Title is too long (maximum 100 characters).")
    return True


def validate_task_description(description):
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be only spaces.")
    if len(description) > 500:
        raise ValueError("Description is too long (maximum 500 characters).")
    return True


def validate_due_date(due_date):
    if len(due_date) != 10:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    return True