import re
import csv

with open("data.txt", "r") as f:
    text = f.read()

emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}', text)

unique_emails = list(set(emails))

print("Emails:", unique_emails)
print("Count:", len(unique_emails))

# save to csv
with open("emails.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Emails"])
    
    for e in unique_emails:
        writer.writerow([e])