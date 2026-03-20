import smtplib
import time
import os
import socket
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

SENDER_EMAIL = "exmaple@gmail.com" # your email to send (use gmail)
SENDER_PASSWORD = "xxxxxxxxxxxxxxxx"   # your 16-char Gmail App Password

CV_PATH = "example.pdf" # make sure to put your cv in the same folder

SUBJECT = "Internship Application [Name] | Mapua University"

BODY = """\
Good Day!

Input body

I have attached my CV below for your reference.

Sincerely,
[Name]
[Email]
[Number]
"""

# add emails in a list 
RECIPIENTS = [
    "Company@example.com",
]
 
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
DELAY_BETWEEN_EMAILS = 5
 
 
def resolve_ipv6(hostname: str) -> str:
    results = socket.getaddrinfo(hostname, None, socket.AF_INET6)
    if results:
        return results[0][4][0]
    raise RuntimeError(f"Could not resolve IPv6 address for {hostname}")
 
def connect(smtp_ip: str) -> smtplib.SMTP:
    server = smtplib.SMTP(smtp_ip, SMTP_PORT)
    server.ehlo(SMTP_SERVER)
    server.starttls()
    server.ehlo(SMTP_SERVER)
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    print("  [SMTP] Connected and logged in.")
    return server
 
def build_email(to_address: str) -> MIMEMultipart:
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_address
    msg["Subject"] = SUBJECT
 
    msg.attach(MIMEText(BODY, "plain"))
 
    if not os.path.exists(CV_PATH):
        raise FileNotFoundError(f"CV file not found: {CV_PATH}")
 
    with open(CV_PATH, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{os.path.basename(CV_PATH)}"',
    )
    msg.attach(part)
 
    return msg

def main():
    if not os.path.exists(CV_PATH):
        print(f"ERROR: CV file not found at '{CV_PATH}'. Update CV_PATH and try again.")
        return
 
    print("=" * 50)
    print(f"LIVE RUN — sending to {len(RECIPIENTS)} recipients")
    print("=" * 50)
 
    try:
        smtp_ip = resolve_ipv6(SMTP_SERVER)
        print(f"Resolved {SMTP_SERVER} → {smtp_ip}")
    except Exception as e:
        print(f"IPv6 resolution failed ({e}), using hostname...")
        smtp_ip = SMTP_SERVER
 
    print(f"Connecting to {smtp_ip}:{SMTP_PORT} as {SENDER_EMAIL} ...\n")
 
    sent = []
    failed = []
 
    server = connect(smtp_ip)
 
    for i, recipient in enumerate(RECIPIENTS, start=1):
        try:
            msg = build_email(recipient)
            server.sendmail(SENDER_EMAIL, recipient, msg.as_string())
            print(f"[{i}/{len(RECIPIENTS)}] ✓ Sent to {recipient}")
            sent.append(recipient)
 
        except smtplib.SMTPServerDisconnected:
            # Connection dropped — reconnect and retry once
            print(f"[{i}/{len(RECIPIENTS)}] ⚠ Connection dropped. Reconnecting...")
            try:
                server = connect(smtp_ip)
                msg = build_email(recipient)
                server.sendmail(SENDER_EMAIL, recipient, msg.as_string())
                print(f"[{i}/{len(RECIPIENTS)}] ✓ Sent to {recipient} (after reconnect)")
                sent.append(recipient)
            except Exception as retry_err:
                print(f"[{i}/{len(RECIPIENTS)}] ✗ Failed after reconnect — {recipient}: {retry_err}")
                failed.append((recipient, str(retry_err)))
 
        except Exception as e:
            print(f"[{i}/{len(RECIPIENTS)}] ✗ Failed — {recipient}: {e}")
            failed.append((recipient, str(e)))
 
        if i < len(RECIPIENTS):
            time.sleep(DELAY_BETWEEN_EMAILS)
 
    try:
        server.quit()
    except Exception:
        pass
 
    print(f"\n{'='*50}")
    print(f"Done. {len(sent)} sent, {len(failed)} failed.")
    if failed:
        print("\nFailed recipients:")
        for addr, err in failed:
            print(f"  {addr}: {err}")
    else:
        print("All emails sent successfully!")
 
 
if __name__ == "__main__":
    main()
