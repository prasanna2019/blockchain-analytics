FORBIDDEN = ["delete", "update", "drop", "insert"]

def validate_sql(sql: str):
    lowered = sql.lower()
    for word in FORBIDDEN:
        if word in lowered:
            raise ValueError(f"Forbidden keyword detected: {word}")
    return True
