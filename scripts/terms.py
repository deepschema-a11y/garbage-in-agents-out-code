"""terms.py - flag field help texts that use a term without defining it."""
GLOSSARY = {"service instance", "service offering", "support group"}
AMBIGUOUS = {"service", "application", "owner", "system"}

def vague(help_text):
    text = help_text.lower()
    for term in GLOSSARY:
        text = text.replace(term, "")
    return sorted(w for w in AMBIGUOUS if w in text.split())

if __name__ == "__main__":
    print(vague("Choose the service or application owner"))
