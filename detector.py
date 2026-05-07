suspicious_keywords = [
    "urgent", "verify", "click here", "password", "bank", "suspended"
]

def check_email(email):
    score = 0
    email_lower = email.lower()

    for word in suspicious_keywords:
        if word in email_lower:
            score += 1

    if score >= 2:
        return "⚠️ Phishing Detected"
    else:
        return "✅ Likely Safe"


with open("emails.txt", "r") as file:
    for line in file:
        result = check_email(line.strip())
        print(f"{result}: {line.strip()}")