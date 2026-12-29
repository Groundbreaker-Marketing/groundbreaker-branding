// Run from the groundbreaker-website folder: node <this file> <output folder>. Put her photo in that folder first as ash4.jpg
// (Pictures/20251224/ashley-christian-podcast-headshot-4.jpg, resized to 1400 px wide).
import { createRequire } from 'node:module'; import fs from 'node:fs'; import os from 'node:os';
const rq=createRequire(process.cwd()+'/package.json'); const {chromium}=rq('playwright-core'), sharp=rq('sharp');
const S=process.argv[2], L=os.homedir()+'/apps/groundbreaker-branding/brand-2027/logos';
const font=f=>'data:font/woff2;base64,'+fs.readFileSync('node_modules/'+f).toString('base64');
const mark='data:image/svg+xml;base64,'+fs.readFileSync(L+'/gm-mark/groundbreaker-mark-on-dark.svg').toString('base64');
const N='#0d2925',M='#ddf4ec',B='#8c2f47';
const css=`@font-face{font-family:Gloock;src:url(${font('@fontsource/gloock/files/gloock-latin-400-normal.woff2')})}@font-face{font-family:DM;font-weight:100 1000;src:url(${font('@fontsource-variable/dm-sans/files/dm-sans-latin-wght-normal.woff2')})}*{box-sizing:border-box}body{margin:0;width:2560px;height:1440px;background:${N};color:${M};font-family:DM;overflow:hidden;position:relative}h1{margin:0;font-family:Gloock;font-weight:400;letter-spacing:-.005em;white-space:nowrap}.a{position:absolute}`;
const bubbles=w=>`<svg viewBox="118 282 566 322" width="${w}" style="display:block;overflow:visible;flex:none"><g stroke-linejoin="round" stroke-width="28"><path fill="${M}" stroke="${M}" d="M139 361L362 306V428L149 458Z"/><path fill="${M}" d="M216 462C228 500 222 526 193 546C242 534 266 506 274 452Z"/><path fill="${B}" stroke="${B}" d="M422 341L664 394V484L406 450Z"/><path fill="${B}" d="M560 470C560 530 568 572 582 598C582 546 588 512 606 474Z"/></g><g font-family="Gloock" text-anchor="middle"><text transform="translate(251 414) rotate(-11)" font-size="100" fill="${N}">Pod</text><text transform="translate(536 448) rotate(10)" font-size="100" fill="#fff">Cast</text></g></svg>`;

const photo='data:image/jpeg;base64,'+fs.readFileSync(S+'/ash4.jpg').toString('base64');
const h=`<div class="a" style="inset:0;background:linear-gradient(115deg,transparent 30%,#12342e 30.05%,#12342e 50%,transparent 50.05%)"></div><div class="a" style="left:1375px;top:268px;width:900px;height:1172px;overflow:hidden;clip-path:polygon(26% 7%,100% 0,82% 100%,0 100%)"><img src="${photo}" style="width:900px;display:block"></div><h1 class="a" style="left:540px;top:520px;font-size:138px;line-height:1">The #2 Septic</h1><div class="a" style="left:540px;top:680px;display:flex;align-items:center;gap:44px">${bubbles(430)}<div style="font-size:42px;line-height:1.25;color:#fff;font-weight:500;padding-bottom:40px;white-space:nowrap">New episodes<br>every Wednesday</div></div>`;
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const p=await b.newPage({viewport:{width:2560,height:1440}});await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);
const s=await p.screenshot();await b.close();
await sharp(s).flatten().png({compressionLevel:9}).toFile(S+'/banner.png');
await sharp(s).extract({left:507,top:508,width:1546,height:424}).jpeg({quality:88}).toFile(S+'/youtube-strip.jpg');
await sharp(s).resize(1200).jpeg({quality:86}).toFile(S+'/youtube.jpg');
