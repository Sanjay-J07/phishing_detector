import re
from urllib.parse import urlparse

print("=== Advanced Phishing URL Detector ===\n")

url = input("Enter URL: ").strip()

score = 0
warnings = []

# Parse URL
parsed = urlparse(url)
domain = parsed.netloc

print(f"\n🌐 Domain: {domain}")

# Rule 1: HTTPS check
if url.startswith("https://"):
    score += 2
else:
    warnings.append("Not using HTTPS")

# Rule 2: URL length
if len(url) > 75:
    warnings.append("URL is too long")
    score -= 1

# Rule 3: Suspicious symbols
if "@" in url:
    warnings.append("Contains '@' symbol")
    score -= 2

if "-" in domain:
    warnings.append("Hyphen in domain")
    score -= 1

# Rule 4: Too many subdomains
if domain.count(".") > 3:
    warnings.append("Too many subdomains")
    score -= 1

# Rule 5: IP address instead of domain
if re.search(r"\d+\.\d+\.\d+\.\d+", domain):
    warnings.append("Using IP address instead of domain")
    score -= 3

# Rule 6: Suspicious keywords
keywords = ["login", "verify", "secure", "update", "bank", "account", "free"]

for word in keywords:
    if word in url.lower():
        warnings.append(f"Suspicious keyword: {word}")
        score -= 1

# Rule 7: Double slash trick
if "//" in url[8:]:
    warnings.append("Redirect using '//' detected")
    score -= 1

# Rule 8: Shortened URL services
shorteners = ["bit.ly", "tinyurl.com", "goo.gl"]
for short in shorteners:
    if short in domain:
        warnings.append("URL shortener detected")
        score -= 2

# Final Result
print("\n🔍 Analysis Report:")
for w in warnings:
    print(f"⚠️ {w}")

print(f"\n📊 Score: {score}")

# Classification
if score >= 2:
    print("✅ Likely Safe URL")
elif 0 <= score < 2:
    print("⚠️ Suspicious URL")
else:
    print("❌ High Risk Phishing URL")