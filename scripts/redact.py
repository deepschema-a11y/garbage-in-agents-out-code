"""redact.py - strip addresses from text before it leaves the platform."""
import re

IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

def redact(text):
    return IPV4.sub("[address]", text)

if __name__ == "__main__":
    print(redact("db01 listens on 10.4.2.17 and 10.4.2.18"))
