// Groundbreaker's frame for automatic emails (2027 brand): the logo on Night Forest, then the email.
//
// Source: groundbreaker-branding/email-kit (mail_frame.py and mailframe.mjs say the same thing). Change it
// there first, then copy it. Never throws: an alert that cannot be framed goes out as it was written.

// Not the copy on the website: that domain tells browsers not to show its images on other sites (webmail).
const LOGO = 'https://podcast.groundbreakermarketing.com/images/newsletter/email-logo-on-dark-b47f80d2.png';
const MARK = 'data-gm-mail';

// Mail apps show the first words beside the subject. Without this they would show the logo's alt text.
function preview(html) {
  let t = html.replace(/<(style|script)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]*>/g, ' ').split(/\s+/).filter(Boolean).join(' ');
  if (t.length > 140) t = t.slice(0, 140).replace(/\s+\S*$/, '');
  return t.replace(/&[#\w]*$/, '');
}

export function mailFrame(html) {
  try {
    if (!html || html.includes(MARK) || /<(!doctype|html|body)\b/i.test(html)) return html;
    return `<div style="display:none;max-height:0;overflow:hidden">${preview(html)}</div>`
      + `<table ${MARK} role="presentation" width="100%" cellpadding="0" cellspacing="0" `
      + 'style="max-width:680px;margin:0 auto;border-collapse:collapse;background:#ffffff">'
      + '<tr><td bgcolor="#0D2925" style="background:#0D2925;padding:16px 22px">'
      + `<img src="${LOGO}" alt="Groundbreaker Marketing" width="180" height="36" `
      + 'style="display:block;border:0;width:180px;height:36px;color:#DDF4EC;font:16px Georgia,serif"></td></tr>'
      + '<tr><td style="padding:20px 22px 24px;border:1px solid #DDF4EC;border-top:0;color:#0D2925;'
      + 'font:15px/1.55 \'DM Sans\',Arial,Helvetica,sans-serif">'
      + `${html}</td></tr></table>`;
  } catch {
    return html;
  }
}
