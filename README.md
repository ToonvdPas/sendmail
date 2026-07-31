# Example
```
$ export MAIL_PASSWORD="secret"
echo "This is a test message via a pipe" | ./sendmail.py --username user@example.com --mail_subject "Test msg via pipe" --mail_from user@example.com --mail_to someone@somedomain.com --smtp_server mail.example.com --smtp_port 587
```
