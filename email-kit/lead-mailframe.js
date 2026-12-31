// The Groundbreaker look (2027 brand) for the lead email a website form sends to the client:
// our logo on dark green, then the lead. Only for mail to the client, never mail to a visitor.
//
// Source: groundbreaker-branding/email-kit/lead-mailframe.js. Change it there first, then copy it.
// Never throws: a lead that cannot be framed goes out as it was written.

// Not the copy on groundbreakermarketing.com: that domain tells browsers not to show its images
// on other sites, which hides them in some webmail.
const LOGO = 'https://podcast.groundbreakermarketing.com/images/newsletter/email-logo-on-dark-b47f80d2.png';
const MARK = 'data-gm-mail';
const CELL = 'border:1px solid #d5e3dd;padding:8px 10px;vertical-align:top;color:#0D2925;'
  + "font:15px/1.5 'DM Sans',Arial,Helvetica,sans-serif";
const HEAD = 'margin:0 0 14px;color:#0D2925;font:400 22px/1.3 Georgia,serif';

// Mail apps show the first words beside the subject. Without this they would show the logo's alt text.
function preview(html) {
  let t = html.replace(/<[^>]*>/g, ' ').split(/\s+/).filter(Boolean).join(' ');
  if (t.length > 140) t = t.slice(0, 140).replace(/\s+\S*$/, '');
  return t.replace(/&[#\w]*$/, '');
}

export function leadFrame(html) {
  try {
    if (!html || html.includes(MARK) || /<(!doctype|html|body)\b/i.test(html)) return html;
    const inner = html
      .replace(/<h2\b[^>]*>/g, () => `<h2 style="${HEAD}">`)
      .replace(/<table\b[^>]*>/g, () => '<table cellpadding="0" cellspacing="0" style="border-collapse:collapse">')
      .replace(/<td\b[^>]*>/g, (tag) => `<td style="${CELL}${/font-weight/.test(tag) ? ';font-weight:700' : ''}">`);
    return `<div style="display:none;max-height:0;overflow:hidden">${preview(html)}</div>`
      + `<table ${MARK} role="presentation" width="100%" cellpadding="0" cellspacing="0" `
      + 'style="max-width:680px;margin:0 auto;border-collapse:collapse;background:#ffffff">'
      + '<tr><td bgcolor="#0D2925" style="background:#0D2925;padding:16px 22px">'
      + `<img src="${LOGO}" alt="Groundbreaker Marketing" width="180" height="36" `
      + 'style="display:block;border:0;width:180px;height:36px;color:#DDF4EC;font:16px Georgia,serif"></td></tr>'
      + '<tr><td style="padding:20px 22px 24px;border:1px solid #DDF4EC;border-top:0;color:#0D2925;'
      + "font:15px/1.55 'DM Sans',Arial,Helvetica,sans-serif\">"
      + `${inner}</td></tr></table>`;
  } catch {
    return html;
  }
}
