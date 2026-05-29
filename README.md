# Secure Coding Review Project

## Overview

This project demonstrates a secure coding review process using Python. A vulnerable login application was analyzed for security flaws and then improved using secure coding practices.

---

## Tools Used

* Python
* Bandit
* Visual Studio Code
* GitHub

---

## Project Files

| File Name                       | Description                       |
| ------------------------------- | --------------------------------- |
| login.py                        | Vulnerable login application      |
| secure_login.py                 | Improved secure login application |
| Secure_Coding_Review_Report.pdf | Detailed project report           |
| screenshots                     | Output screenshots                |

---

## Vulnerabilities Identified

* Hardcoded credentials
* Weak password
* No password hashing
* Lack of input validation

---

## Security Improvements

* Password hashing using SHA-256
* Strong password implementation
* Better authentication practices

---

## How to Run the Project

### Run Vulnerable Code

```bash id="jlwm44"
python login.py
```

### Run Secure Code

```bash id="jlwm77"
python secure_login.py
```

### Run Bandit Scan

```bash id="jlwm11"
python -m bandit login.py
```

---

## Conclusion

This project demonstrates how secure coding practices can improve software security and reduce vulnerabilities.
