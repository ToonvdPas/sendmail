# Example supplying the body text through a pipe
```
$ export MAIL_PASSWORD="secret"
$ echo "This is a test message via a pipe" | sendmail.py --username user@example.com --mail_subject "Test msg via pipe" --mail_from user@example.com --mail_to someone@somedomain.com --smtp_server mail.example.com --smtp_port 587
```
# Example supplying the body text by means of a file
```
$ export MAIL_PASSWORD="secret"
$ sendmail.py --username user@example.com --mail_subject "Test msg from file" --mail_from user@example.com --mail_to someone@somedomain.com --smtp_server mail.example.com --smtp_port 587 --msg_file body.txt
```
