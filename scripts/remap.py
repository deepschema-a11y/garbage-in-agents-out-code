"""remap.py - apply an old-to-new group mapping and list what has no target."""
def remap(cis, mapping):
    """cis: {ci: group}"""
    changes, unmapped = {}, set()
    for ci, group in cis.items():
        if group in mapping:
            if mapping[group]:
                changes[ci] = mapping[group]
            else:
                unmapped.add(group)
    return changes, sorted(unmapped)

if __name__ == "__main__":
    print(remap({"db1": "Infra DB", "web1": "Web Ops"},
                {"Infra DB": "Platform Data", "Web Ops": ""}))
