import time
import types
import smtplib
from app import send_high_priority_notification

class DummySMTP:
    def __init__(self, host, port, timeout=20):
        self.host = host; self.port = port; self.timeout = timeout; self.started = False; self.logged = False; self.sent = []
    def ehlo(self): pass
    def starttls(self): self.started = True
    def login(self, user, pwd): self.logged = True
    def send_message(self, msg): self.sent.append(msg)
    def __enter__(self): return self
    def __exit__(self, exc_type, exc, tb): pass

# Monkeypatch smtplib.SMTP
orig_smtp = smtplib.SMTP
smtplib.SMTP = DummySMTP

# Force environment style flags
import os
os.environ['EMAIL_ENABLED'] = '1'
# Provide dummy credentials and recipient
os.environ['SMTP_USER'] = 'test@example.com'
os.environ['SMTP_APP_PASSWORD'] = 'dummy'
os.environ['ALERT_RECIPIENTS'] = 'test@example.com'

# Re-import (optional) or just call since function reads module-level vars already set on first import.

send_high_priority_notification(
    complaint="Serious outage in water pipeline",
    probs={'High':0.91,'Medium':0.05,'Low':0.02,'Invalid':0.02},
    predicted='High'
)

# Give background thread a moment
time.sleep(0.5)

# Restore original SMTP
smtplib.SMTP = orig_smtp
print('Email notification test executed (mocked).')
