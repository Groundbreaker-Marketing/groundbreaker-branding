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

Buttons are Night Forest with white text, links are Pine, quoted text sits on light gray `#F4F6F5` (no mint backgrounds: Ashley, 2027-01-01). Red stays for problems.
Emails written as a letter from a person (Bill's scripts, post reviews, the growth plan) are not framed.

The logo is one hosted file, `images/newsletter/email-logo-on-dark-b47f80d2.png` in the `gbm-podcast` R2 bucket. To change the
logo in every email at once, put the new 780 x 156 PNG at that same name and purge its URL in Cloudflare (done 2027-01-01
for the capital M logo), so no repo needs a new copy of the frame.

## Website form lead emails

`lead-mailframe.js` is the same header for the email a website form sends to the client. Each client site carries it as
`functions/_lib/mailframe.js` (`astro/functions/_lib/` on the rebuilt sites), and the site kit does from 1.14.0
(`architect/launch-kit/kit`). It is only for mail to the client: anything a visitor or job applicant receives stays in
the client's own name. Left out: Diamond H3, Aeris, and the clients moving to Main Course Media (Family First, Grace Air,
AryCo, Lamance).
