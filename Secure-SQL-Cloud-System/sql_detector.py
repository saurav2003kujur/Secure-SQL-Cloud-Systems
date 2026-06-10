patterns = [
    "'",
    "--",
    ";",
    "DROP",
    "UNION",
    "OR 1=1",
    "SELECT *",
]

def is_suspicious(text):

    text = text.upper()

    for pattern in patterns:
        if pattern.upper() in text:
            return True

    return False