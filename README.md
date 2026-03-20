# AutoEmail_Companies

This project sends internship application emails (with your CV attached) to a list of company emails using Gmail SMTP.

## 1) Set up a Gmail App Password

`internship-auto.py` uses Gmail SMTP and requires a **16-character App Password** (not your regular Gmail password).

1. Open your Google Account: `https://myaccount.google.com/`
2. Go to **Security**.
3. Turn on **2-Step Verification** (required before App Passwords are available).
4. In Security, open **App passwords**.
5. Create a new app password (for example: Mail / Other custom name).
6. Copy the generated 16-character password.

Then update these lines in:
`/home/runner/work/AutoEmail_Companies/AutoEmail_Companies/Auto-Email-Companies/internship-auto.py`

```python
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_16_char_app_password"
```

## 2) Company email input format

Add company emails inside the `RECIPIENTS` list as strings:

```python
RECIPIENTS = [
    "hr@company1.com",
    "careers@company2.com",
    "recruitment@company3.com",
]
```

Each email must be wrapped in quotes and separated by commas.

## 3) Other required values

In the same file, update:

- `CV_PATH` to your CV filename/path (example: `"my_cv.pdf"`)
- `SUBJECT` and `BODY` to your preferred email content

Make sure your CV file exists in the path you set.

## 4) Run the script from terminal

From the repository root:

```bash
cd /home/runner/work/AutoEmail_Companies/AutoEmail_Companies
python /home/runner/work/AutoEmail_Companies/AutoEmail_Companies/Auto-Email-Companies/internship-auto.py
```

If your system uses `python3`, run:

```bash
python3 /home/runner/work/AutoEmail_Companies/AutoEmail_Companies/Auto-Email-Companies/internship-auto.py
```
