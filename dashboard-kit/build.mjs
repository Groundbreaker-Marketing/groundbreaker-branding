// Builds dist/ from src/ and the 2027 logos (../brand-2027/logos). Run after any change: node dashboard-kit/build.mjs
// dist/gbm-dash.css  for static dashboard pages: page tokens + the bar (link it, or paste it into a <style>)
// dist/gbm-bar.css   the bar alone, for pages that keep their own palette (client-facing pages)
// dist/gbm-dash.js   for Workers and Pages Functions that render HTML strings (no browser JS)
// dist/gbm-favicon.svg, gbm-favicon-32.png, gbm-touch-icon.png   the GM favicon, for static pages
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const appsRoot = join(here, '../..'); // ~/apps: every gate file is a path under it
const kit = JSON.parse(readFileSync(join(here, 'kit.json'), 'utf8'));
const read = (p) => readFileSync(join(here, p), 'utf8').trim();
const dataUri = (p, type) => `data:${type};base64,${readFileSync(join(here, p)).toString('base64')}`;
const min = (css) => css.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\n\s*/g, '\n').replace(/\n+/g, '\n').trim();
// Inline copies: no role/label (the link around them carries the name), a class for CSS.
const inline = (file, cls) => read(file).replace(/ width="\d+" height="\d+"/, '').replace(' role="img" aria-label="Groundbreaker Marketing"', ` class="${cls}" aria-hidden="true" focusable="false"`);
const LOGOS = '../brand-2027/logos';
const art = { // dist name -> the 2027 file
  'gbm-logo.svg': `${LOGOS}/full-logo/groundbreaker-logo-on-light.svg`, 'gbm-logo-reverse.svg': `${LOGOS}/full-logo/groundbreaker-logo-on-dark.svg`,
  'gbm-mark.svg': `${LOGOS}/gm-mark/groundbreaker-mark-on-light.svg`, 'gbm-mark-reverse.svg': `${LOGOS}/gm-mark/groundbreaker-mark-on-dark.svg`,
  'gbm-favicon.svg': `${LOGOS}/favicon/gbm-favicon.svg`, 'gbm-favicon-32.png': `${LOGOS}/favicon/gbm-favicon-32.png`, 'gbm-touch-icon.png': `${LOGOS}/favicon/gbm-touch-icon.png`,
};

// ── App picker: who sees each app, read from that app's own gate config ──────────────────
// A value is a JSON array ('["a@x","b@x"]') or a comma list ("a@x,b@x"), on one line.
function readVar(file, name) {
  const text = readFileSync(join(appsRoot, file), 'utf8');
  const m = text.match(new RegExp(`^\\s*${name}\\s*=\\s*(['"])(.*?)\\1\\s*(#.*)?$`, 'm'));
  if (!m) throw new Error(`${file}: ${name} not found (the app picker reads it to decide who sees the app)`);
  return m[2];
}
const list = (v) => (v.trim().startsWith('[') ? JSON.parse(v) : v.split(',')).map((s) => String(s).trim().toLowerCase()).filter(Boolean);
const registry = JSON.parse(readFileSync(join(here, 'apps.json'), 'utf8')).apps;
const apps = registry.map((a) => {
  let who = a.who || {};
  if (a.gate) {
    who = {};
    if (a.gate.emails) who.emails = list(readVar(a.gate.file, a.gate.emails));
    if (a.gate.domain) who.domain = readVar(a.gate.file, a.gate.domain).trim().toLowerCase();
  }
  return { id: a.id, name: a.name, url: a.url, who };
});

const banner = `Groundbreaker dashboard kit v${kit.version}. Generated from groundbreaker-branding/dashboard-kit; do not edit here. Change the kit, then run its sync.`;
const barCss = `${min(read('src/bar.css'))}\n${min(read('src/chrome.css'))}`;
const css = `${min(read('src/tokens.css'))}\n${barCss}`;
// The GM favicon. Workers carry it inline (data: URIs, so it needs no route and works under every
// dashboard's CSP: each allows img-src data:); static pages link the files sync.mjs copies beside them.
// The PNG is for browsers without SVG favicons; the touch icon is for an iPhone home screen.
const favicon = (svg, png, touch) => `<link rel="icon" href="${png}" sizes="32x32"><link rel="icon" href="${svg}" type="image/svg+xml"><link rel="apple-touch-icon" href="${touch}">`;
const faviconInline = favicon(dataUri(art['gbm-favicon.svg'], 'image/svg+xml'), dataUri(art['gbm-favicon-32.png'], 'image/png'), dataUri(art['gbm-touch-icon.png'], 'image/png'));
const faviconFiles = favicon('/gbm-favicon.svg', '/gbm-favicon-32.png', '/gbm-touch-icon.png');
const fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:opsz,wght@9..40,400..800&family=Gloock&family=Source+Serif+4:opsz,wght@8..60,600&display=swap">';

const js = `// ${banner}

export const KIT_VERSION = ${JSON.stringify(kit.version)};
export const FONT_LINKS = ${JSON.stringify(fonts)};
// The GM favicon for a page's <head>, inline. FAVICON_FILE_LINKS points at the synced files instead.
export const FAVICON_LINKS = ${JSON.stringify(faviconInline)};
export const FAVICON_FILE_LINKS = ${JSON.stringify(faviconFiles)};
export const DASH_CSS = ${JSON.stringify(css)};
export const BAR_CSS = ${JSON.stringify(barCss)};
export const LOGO_REVERSE = ${JSON.stringify(inline(art['gbm-logo-reverse.svg'], 'gbm-logo'))};
export const MARK_REVERSE = ${JSON.stringify(inline(art['gbm-mark-reverse.svg'], 'gbm-mark'))};
export const LOGO_COLOR = ${JSON.stringify(inline(art['gbm-logo.svg'], 'gbm-logo'))};
// The GM mark the bar shows. Its G takes the text color (--gbm-logo: forest on white, mint in
// dark mode); the M takes --gbm-cut (berry on white, lime in dark mode).
export const MARK = ${JSON.stringify(inline(art['gbm-mark.svg'], 'gbm-mark').replace('fill="#0d2925"', 'fill="currentColor"').replace('fill="#8c2f47"', 'fill="var(--gbm-cut,#8c2f47)"'))};

// Who may open each app, read from each app's own allowlist when the kit was built.
export const APPS = ${JSON.stringify(apps)};

// The apps this email can open, in picker order. \`current\` (the app rendering the page) always
// stays in: the viewer is already inside it.
export function appsFor(email, current = '') {
  const e = String(email || '').trim().toLowerCase();
  const ok = (w) => !!e && (((w.emails || []).includes(e)) || (!!w.domain && e.endsWith('@' + w.domain)));
  return APPS.filter((a) => a.id === current || ok(a.who));
}

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

// The bar: white, with the GM mark and the app name. \`right\` is trusted HTML from the app (filters, buttons); everything else is escaped.
// Pass \`current\` (this app's id in APPS) and the signed-in \`email\` to add the app picker: an
// Apps menu in the bar and a rail after it (place the returned HTML as a direct child of <body>).
// It lists only the apps that email can open, and only when there are two or more.
// Pass the page's section \`tabs\` here too (the items for tabs(), or HTML tabs() already made) so
// the bar and tabs stick to the top of the screen together while the page scrolls.
// \`badges\`: a count to show beside an app in the picker, by app id ({ 'team-chat': 3 }); the Apps menu shows their sum.
// \`hide\`: app ids to leave out for this viewer, when the app rendering the page knows its own gate better than the list does.
export function bar({ app, home = '/', user = '', signOut = '', signOutLabel = 'Sign out', right = '', current = '', email = '', tabs: sections = '', badges = {}, hide = [] }) {
  const initial = String(user || '').trim().charAt(0).toUpperCase();
  const who = user ? \`<span class="gbm-av" aria-hidden="true">\${esc(initial)}</span><span class="gbm-user">\${esc(user)}</span>\` : '';
  const out = signOut ? \`<a href="\${esc(signOut)}">\${esc(signOutLabel)}</a>\` : '';
  const side = right || who || out ? \`<div class="gbm-right">\${right}\${who}\${out}</div>\` : '';
  const mine = current ? appsFor(email, current).filter((a) => a.id === current || !hide.includes(a.id)) : [];
  const links = mine.map((a) => \`<a class="gbm-app-link\${a.id === current ? ' on" aria-current="page' : ''}" href="\${esc(a.url)}"><i></i>\${esc(a.name)}\${badges[a.id] ? \`<span class="badge">\${esc(badges[a.id])}</span>\` : ''}</a>\`).join('');
  const waiting = mine.reduce((n, a) => n + (Number(badges[a.id]) || 0), 0);
  const picker = mine.length > 1;
  const menu = picker ? \`<details class="gbm-apps"><summary>Apps\${waiting ? \` <span class="badge">\${waiting}</span>\` : ''}</summary><nav class="gbm-apps-menu" aria-label="Groundbreaker apps">\${links}</nav></details>\` : '';
  const rail = picker ? \`<nav class="gbm-rail" aria-label="Groundbreaker apps"><div class="gbm-rail-in"><span class="gbm-rail-h">Apps</span>\${links}</div></nav>\` : '';
  const strip = Array.isArray(sections) ? tabs(sections) : sections;
  return \`<div class="gbm-top"><header class="gbm-bar"><a class="gbm-brand" href="\${esc(home)}" aria-label="Groundbreaker Marketing \${esc(app)}, home">\${MARK}<span class="gbm-app">\${esc(app)}</span></a>\${menu}\${side}</header>\${strip}</div>\${rail}\`;
}

// Section tabs. items: [{ href, label, on, badge }]
export function tabs(items, label = 'Sections') {
  const a = (t) => \`<a href="\${esc(t.href)}"\${t.on ? ' class="on" aria-current="page"' : ''}>\${esc(t.label)}\${t.badge ? \` <span class="badge">\${esc(t.badge)}</span>\` : ''}</a>\`;
  return \`<nav class="gbm-tabs" aria-label="\${esc(label)}">\${items.map(a).join('')}</nav>\`;
}
`;

mkdirSync(join(here, 'dist'), { recursive: true });
writeFileSync(join(here, 'dist/gbm-dash.css'), `/* ${banner} */\n${css}\n`);
writeFileSync(join(here, 'dist/gbm-bar.css'), `/* ${banner} */\n${barCss}\n`);
writeFileSync(join(here, 'dist/gbm-dash.js'), js);
for (const f of ['gbm-logo.svg', 'gbm-logo-reverse.svg', 'gbm-mark.svg', 'gbm-mark-reverse.svg', 'gbm-favicon.svg']) writeFileSync(join(here, 'dist', f), read(art[f]) + '\n');
for (const f of ['gbm-favicon-32.png', 'gbm-touch-icon.png']) writeFileSync(join(here, 'dist', f), readFileSync(join(here, art[f])));
console.log(`built dashboard kit v${kit.version}: dist/gbm-dash.css (${css.length} B), dist/gbm-dash.js`);
console.log('app picker (read from each gate):');
for (const a of apps) console.log(`  ${a.name.padEnd(15)} ${[a.who.domain ? '@' + a.who.domain : '', ...(a.who.emails || [])].filter(Boolean).join(', ') || 'nobody'}`);
