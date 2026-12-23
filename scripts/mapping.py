"""mapping.py - apply a field map and report what did not fit."""
MAP = {"Host": ("name", str.lower), "Serial No": ("serial_number", str.upper),
       "Env": ("environment", {"prd": "Production", "tst": "Test"}.get)}

def transform(row):
    out, problems = {}, []
    for src, (target, fn) in MAP.items():
        raw = row.get(src, "").strip()
        value = fn(raw.lower() if src == "Env" else raw) if raw else None
        if raw and value is None:
            problems.append(f"{src}={raw}")
        elif value:
            out[target] = value
    return out, problems

if __name__ == "__main__":
    print(transform({"Host": "APP01", "Serial No": "ab12", "Env": "PRD"}))
    print(transform({"Host": "APP02", "Env": "qa"}))
