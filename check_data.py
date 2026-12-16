import csv
import re
import sys

path = sys.argv[1]

with open(path, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

print(f"Мөрийн тоо: {len(rows)}")

FIELDS = ["name", "email", "age", "country", "role"]
issues = 0

for n, r in enumerate(rows, start=2):
    for field in FIELDS:
        if r[field].strip() == "":
            print(f"Мөр {n}: {field} хоосон")
            issues += 1

EMAIL_RE = r"[^@\s]+@[^@\s]+\.[^@\s]+"
emails = {}

for n, r in enumerate(rows, start=2):
    email = r["email"].strip()
    if email == "":
        continue
    if re.fullmatch(EMAIL_RE, email) is None:
        print(f"Мөр {n}: email={email} — формат буруу")
        issues += 1
    emails.setdefault(email.lower(), []).append(n)

for email, lines in emails.items():
    if len(lines) > 1:
        print(f"Мөр {', '.join(map(str, lines))}: {email} давхардсан")
        issues += 1

for n, r in enumerate(rows, start=2):
    age = r["age"].strip()
    if age == "":
        continue
    try:
        value = int(age)
    except ValueError:
        print(f"Мөр {n}: age={age} — тоо биш")
        issues += 1
        continue
    if not 0 < value < 120:
        print(f"Мөр {n}: age={value} — мужаас гадуур")
        issues += 1

print(f"Нийт асуудал: {issues}")