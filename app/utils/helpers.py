from datetime import datetime

def get_current_time():
    return datetime.utcnow()


def generate_reference(prefix: str):
    import uuid
    return f"{prefix}-{uuid.uuid4().hex[:8]}"
