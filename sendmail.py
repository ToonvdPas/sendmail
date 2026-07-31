#!/usr/bin/env python3

import sys
import argparse
import smtplib
import email.mime.text
import syslog
import os,time
from email.mime.text import MIMEText

# Parse the commandline arguments.  The password is received via the environment variable MAIL_PASSWORD.
parser = argparse.ArgumentParser(description='This program enables you to send e-mail messages from a script or the commandline.')
parser.add_argument('--username',    required=True)      # The username with which to log on to the mailserver
parser.add_argument('--mail_subject',required=True)      # The subject of the message
parser.add_argument('--mail_from',   required=True)      # The address to send from
parser.add_argument('--mail_to',     required=True)      # The address to send to
parser.add_argument('--msg_file',    default=sys.stdin)  # The body of the message (plain text)
parser.add_argument('--smtp_server', required=True)      # The FQDN of the mailserver
parser.add_argument('--smtp_port',   required=True)      # The TCP port on the mailserver to connect to
args = parser.parse_args()

if __name__ == "__main__":
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')

    # Read in the message body...
    if args.msg_file == sys.stdin:
        # ...from stdin (this is the default)
        msg = MIMEText(sys.stdin.read())
    else:
        # ...from a file (if supplied via the argument --msg_file)
        with open(args.msg_file, 'rb') as message_file:
            msg = MIMEText(message_file.read())

    # Set some e-mail headers
    msg['Subject'] = args.mail_subject
    msg['From'] = args.mail_from
    msg['To'] = args.mail_to

    # Send the message (MAIL_PASSOWRD should be retrieved from the environment variable)
    with smtplib.SMTP(args.smtp_server, args.smtp_port) as session:
        session.starttls()
        session.login(args.username, MAIL_PASSWORD)
        session.sendmail(args.mail_from, args.mail_to, msg.as_string())
        session.quit()
