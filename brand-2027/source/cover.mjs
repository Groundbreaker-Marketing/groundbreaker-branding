// Run from the groundbreaker-website folder: node <this file> <output folder>. Writes the 3000 px cover PNG.
import { createRequire } from 'node:module'; import fs from 'node:fs'; import os from 'node:os';
const rq=createRequire(process.cwd()+'/package.json'); const {chromium}=rq('playwright-core'), sharp=rq('sharp');
const S=process.argv[2], L=os.homedir()+'/apps/groundbreaker-branding/brand-2027/logos';
const font=f=>'data:font/woff2;base64,'+fs.readFileSync('node_modules/'+f).toString('base64');
const mark='data:image/svg+xml;base64,'+fs.readFileSync(L+'/gm-mark/groundbreaker-mark-on-dark.svg').toString('base64');
const N='#0d2925',M='#ddf4ec',B='#8c2f47';
const css=`@font-face{font-family:Gloock;src:url(${font('@fontsource/gloock/files/gloock-latin-400-normal.woff2')})}@font-face{font-family:DM;font-weight:100 1000;src:url(${font('@fontsource-variable/dm-sans/files/dm-sans-latin-wght-normal.woff2')})}*{box-sizing:border-box}body{margin:0;width:3000px;height:3000px;background:${N};color:${M};font-family:DM;overflow:hidden;position:relative}h1{margin:0;font-family:Gloock;font-weight:400;letter-spacing:-.005em;white-space:nowrap}.a{position:absolute}`;
const bubbles=w=>`<svg viewBox="118 282 566 322" width="${w}" style="display:block;overflow:visible;flex:none"><g stroke-linejoin="round" stroke-width="28"><path fill="${M}" stroke="${M}" d="M139 361L362 306V428L149 458Z"/><path fill="${M}" d="M216 462C228 500 222 526 193 546C242 534 266 506 274 452Z"/><path fill="${B}" stroke="${B}" d="M422 341L664 394V484L406 450Z"/><path fill="${B}" d="M560 470C560 530 568 572 582 598C582 546 588 512 606 474Z"/></g><g font-family="Gloock" text-anchor="middle"><text transform="translate(251 414) rotate(-11)" font-size="100" fill="${N}">Pod</text><text transform="translate(536 448) rotate(10)" font-size="100" fill="#fff">Cast</text></g></svg>`;
const foot=`<div class="a" style="left:180px;bottom:215px;font-size:112px;font-weight:700;color:#fff">Hosted by Ashley Christian</div><img class="a" src="${mark}" style="right:180px;bottom:195px;width:400px">`;
const v={
 'septic-podcast-cover-3000':`<h1 class="a" style="left:180px;top:300px;font-size:434px;line-height:1">The #2 Septic</h1><div class="a" style="left:180px;top:920px">${bubbles(2640)}</div>${foot}`};
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
await Promise.all(Object.entries(v).map(async([n,h])=>{const p=await b.newPage({viewport:{width:3000,height:3000}});await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);
console.log(n,await p.evaluate(()=>[...document.querySelectorAll('h1,svg')].map(e=>{const r=e.tagName=='H1'?(()=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()})():e.getBoundingClientRect();return [e.tagName,Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)].join(' ')})));
const s=await p.screenshot();await sharp(s).flatten().png({compressionLevel:9}).toFile(`${S}/${n}.png`)}));await b.close();
