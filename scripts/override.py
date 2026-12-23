"""override.py - an override needs a person and a reason, and leaves a finding."""
def override(actor, reason, record):
    if not actor or len(reason.split()) < 4:
        raise ValueError("name a person and give a real reason")
    return {"record": record, "cause": "override", "by": actor, "note": reason}

if __name__ == "__main__":
    print(override("lucia", "server was promoted last week", "srv-17"))
