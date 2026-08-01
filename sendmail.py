#!/usr/bin/env python3

import sys
import argparse
import smtplib
import email.mime.text
import syslog
import os,time
import textwrap
from email.mime.text import MIMEText

# Example:
# echo "Dit is een testbericht via een pipe" | ./sendmail.py --username opnsense@hout.vanvergehaald.nl --mail_subject "Test via pipe" --mail_from opnsense@hout.vanvergehaald.nl --mail_to admin@vanvergehaald.nl --smtp_server mail.vanvergehaald.nl --smtp_port 587

# Parse the commandline arguments.  The password is received via the environment variable MAIL_PASSWORD.
parser = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter,
                                 description=textwrap.dedent('''\
This program enables you to send simple e-mail messages from a script or
from the commandline.  Messages can be delivered via port 465 (using SSL)
or via port 587 (using STARTTLS).
Messages must be authenticated via plain text username and password.
The password must be provided via the environment variable MAIL_PASSWORD.
                                                             ''')
                                )
parser.add_argument('--username',    required=True, help='The username with which to log on to the mailserver')
parser.add_argument('--mail_subject',required=True, help='The subject of the message')
parser.add_argument('--mail_from',   required=True, help='The address to send from')
parser.add_argument('--mail_to',     required=True, help='The address to send to')
parser.add_argument('--msg_file',    default=sys.stdin, help='The body of the message (plain text)')
parser.add_argument('--smtp_server', required=True, help='The FQDN of the mailserver')
parser.add_argument('--smtp_port',   required=True, choices=['465', '587'], help='The TCP port on the mailserver to connect to')
if len(sys.argv)==1:
    parser.print_help(sys.stderr)
    sys.exit(2)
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
    if args.smtp_port == '465':
        with smtplib.SMTP_SSL(args.smtp_server, args.smtp_port) as session:
            session.login(args.username, MAIL_PASSWORD)
            session.sendmail(args.mail_from, args.mail_to, msg.as_string())
            session.quit()
    elif args.smtp_port == '587':
        with smtplib.SMTP(args.smtp_server, args.smtp_port) as session:
            session.starttls()
            session.login(args.username, MAIL_PASSWORD)
            session.sendmail(args.mail_from, args.mail_to, msg.as_string())
            session.quit()
    else:
        Print("ERROR - Invalid port number specified")
        os.exit(2)
