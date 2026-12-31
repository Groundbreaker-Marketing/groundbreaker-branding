"""Groundbreaker's frame for automatic emails (2027 brand): the logo on Night Forest, then the email.

Source: groundbreaker-branding/email-kit (mail_frame.py and mailframe.mjs say the same thing). Change it
there first, then copy it. Never raises: an alert that cannot be framed goes out as it was written.
"""
import re

# Not the copy on the website: that domain tells browsers not to show its images on other sites (webmail).
LOGO = "https://podcast.groundbreakermarketing.com/images/newsletter/email-logo-on-dark-b47f80d2.png"
MARK = "data-gm-mail"


def _preview(html):
    # Mail apps show the first words beside the subject. Without this they would show the logo's alt text.
    t = re.sub(r"(?is)<(style|script)\b.*?</\1>", " ", html)
    t = " ".join(re.sub(r"<[^>]*>", " ", t).split())
    if len(t) > 140:
        t = t[:140].rsplit(" ", 1)[0]
    return re.sub(r"&[#\w]*$", "", t)


def mail_frame(html):
    try:
        if not html or MARK in html or re.search(r"(?i)<(!doctype|html|body)\b", html):
            return html
        return (
            f'<div style="display:none;max-height:0;overflow:hidden">{_preview(html)}</div>'
            f'<table {MARK} role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            'style="max-width:680px;margin:0 auto;border-collapse:collapse;background:#ffffff">'
            '<tr><td bgcolor="#0D2925" style="background:#0D2925;padding:16px 22px">'
            f'<img src="{LOGO}" alt="Groundbreaker Marketing" width="180" height="36" '
            'style="display:block;border:0;width:180px;height:36px;color:#DDF4EC;font:16px Georgia,serif"></td></tr>'
            '<tr><td style="padding:20px 22px 24px;border:1px solid #DDF4EC;border-top:0;color:#0D2925;'
            "font:15px/1.55 'DM Sans',Arial,Helvetica,sans-serif\">"
            f'{html}</td></tr></table>')
    except Exception:
        return html
