# 🔐 Advanced Phishing URL Detector

## 📌 Description

A Python-based tool that analyzes URLs and detects potential phishing attacks using rule-based heuristics. It evaluates multiple security indicators such as URL structure, domain characteristics, and suspicious patterns to classify URLs as **Safe, Suspicious, or High Risk**.

---

## 🚀 Features

* 🔍 Detects phishing URLs using multiple rules
* 🌐 Extracts and analyzes domain information
* 🔐 Checks for HTTPS security
* ⚠️ Identifies suspicious patterns:

  * IP-based URLs
  * URL shorteners
  * Suspicious keywords (login, verify, bank, etc.)
  * Too many subdomains
  * Special symbols (`@`, `-`, `//`)
* 📊 Scoring-based classification system
* 🧾 Detailed warning report

---

## 🧠 How It Works

1. User inputs a URL
2. URL is parsed using Python utilities
3. Multiple phishing detection rules are applied
4. Each rule contributes to a risk score
5. Final classification is generated:

   * ✅ Safe
   * ⚠️ Suspicious
   * ❌ High Risk

---

## 🛠️ Technologies Used

* Python
* `re` (Regular Expressions)
* `urllib.parse` (URL parsing)

---

## ▶️ How to Run

```bash id="qz6m7g"
python phishing_detector.py
```

---

## 🧪 Sample Inputs

### 🔹 Safe URL

```id="sl9wbt"
https://www.google.com
```

### 🔹 Suspicious URL

```id="pj9y7u"
http://secure-login-bank.com.verify-user.info
```

### 🔹 High Risk URL

```id="w6e7xf"
http://192.168.0.1/login
```

---

## 📌 Sample Output

```id="u2jqkn"
🌐 Domain: 192.168.0.1

🔍 Analysis Report:
⚠️ Not using HTTPS
⚠️ Using IP address instead of domain
⚠️ Suspicious keyword: login

📊 Score: -3
❌ High Risk Phishing URL
```

---

## 📘 What You Learn

* URL structure and parsing
* Phishing detection techniques
* Pattern recognition using regex
* Scoring-based risk analysis
* Basics of cybersecurity threat detection

---

## ⚠️ Disclaimer

This tool is for educational purposes only.
It uses rule-based detection and may not be 100% accurate. Real-world systems use advanced machine learning and threat intelligence.

---

## 🔮 Future Improvements

* 🌐 WHOIS domain age check
* 🧠 Machine Learning-based detection
* 🔗 Integration with threat intelligence APIs
* 🖥️ GUI or web-based interface
* 📊 Logging and reporting system

---

## 👨‍💻 Author

Sanjay
