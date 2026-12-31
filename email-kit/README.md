# Email frame

The 2027 look for the automatic emails we send: alerts, notices, sign-in links. `mail_frame.py` (Python) and
`mailframe.mjs` (JavaScript) wrap an email's HTML in the logo header. Both do the same thing; change both here
first, then copy to the repos that use them:

| Repo | Where |
|---|---|
| ads-ops | `lib/mail_frame.py`, `call-tracking/lib/mailframe.mjs` |
| account-management, content-machine | `lib/mail_frame.py` |
| automation-runner | `bin/mail_frame.py`, `bin/mailframe.js` (CommonJS copy) |
| finance-jobs | `fin/mail_frame.py` |
| video-machine | `mini/mail_frame.py` |
| gbp-manager | `mail_frame.py` |
| ops-dashboard | `src/notify/mailframe.js` |
| client-access | `functions/_lib/mailframe.js` |

Buttons are Night Forest with white text, links are Pine, quoted text sits on Pale Mint. Red stays for problems.
Emails written as a letter from a person (Bill's scripts, post reviews, the growth plan) are not framed.
