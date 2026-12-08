import re
def email_sender(email_text):
    match = re.search(r'^From:\s*(?:.*<)?([^\s<>]+@[^\s<>]+)>?', email_text, re.MULTILINE)
    return match.group(1) if match else None

def email_recipient(email_text):
    match = re.search(r'^To:\s*(?:.*<)?([^\s<>]+@[^\s<>]+)>?', email_text, re.MULTILINE)
    return match.group(1) if match else None

def email_subject(email_text):
   match = re.search(r'^Subject:\s*(.+)', email_text, re.MULTILINE)
   return match.group(1).strip() if match else None

def email_body(email_text):
   match = re.search(r'\r?\n\r?\n(.*)', email_text, re.DOTALL)
   return match.group(1).strip() if match else None