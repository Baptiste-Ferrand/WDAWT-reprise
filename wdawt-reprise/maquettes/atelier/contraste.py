"""Mesure le contraste de chaque texte des nouveaux écrans : au moins 4,5, ou 3 à partir de 24 px."""
from playwright.sync_api import sync_playwright
import build
from outils import navigateur, servir

build.main(); base=servir()+"/apercu/"
JS="""()=>{const c=document.createElement('canvas').getContext('2d',{willReadFrequently:true});const rgb=s=>{c.clearRect(0,0,1,1);c.fillStyle=s;c.fillRect(0,0,1,1);const d=c.getImageData(0,0,1,1).data;return[d[0],d[1],d[2],d[3]/255]};
const L=([r,g,b])=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const fond=e=>{const p=[];for(let x=e;x;x=x.parentElement){const k=rgb(getComputedStyle(x).backgroundColor);if(k[3]>0){p.push(k);if(k[3]>=1)break}}let o=[255,255,255];for(const k of p.reverse())o=[0,1,2].map(i=>k[i]*k[3]+o[i]*(1-k[3]));return o};
const r={};const w=document.createTreeWalker(document.querySelector('.app'),NodeFilter.SHOW_TEXT);let n=0;
while(w.nextNode()){const t=w.currentNode.data.trim(),e=w.currentNode.parentElement;if(!t||e.closest('.sr,option,[disabled]'))continue;const b=e.getBoundingClientRect(),s=getComputedStyle(e);if(!b.width||s.visibility==='hidden')continue;
const el=document.elementFromPoint(Math.min(innerWidth-1,Math.max(0,b.x+b.width/2)),Math.min(innerHeight-1,Math.max(0,b.y+b.height/2)));
const f=fond(e);let k=rgb(s.color);k=[0,1,2].map(i=>k[i]*k[3]+f[i]*(1-k[3]));const a=L(k),d=L(f),q=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);n++;const min=parseFloat(s.fontSize)>=24?3:4.5;if(q<min)r[t.slice(0,30)+' | '+(e.className||e.tagName)]=q.toFixed(2)}return [n,r]}"""
with sync_playwright() as pw:
    nav=navigateur(pw)
    for f,w,h in [("Home",1440,1840),("Home-dark",1440,1840),("Guest",1440,1090),("Home-first",1440,1450),("Mine-meals",1440,1120),("Mine-days-dark",1440,1200),("Meal",1440,900),("Meal-mine-dark",1440,900),("Meal-edit",1440,1040),("m-Meal-search-dark",390,844),("FoodForm",1440,760),("Foods",1440,900),("Day",1440,1180),("Day-mine-dark",1440,1180),("Day-edit",1440,1040),("Day-sort",1440,900),("Meal-delete",1440,900),("Whey-edit",1440,1200),("m-Day-dark",390,844)]:
        pg=nav.new_page(viewport={"width":w,"height":h}); pg.goto(f"{base}{f}.dc.html"); pg.wait_for_selector("body[data-pret]"); n,r=pg.evaluate(JS); print(f"{f:20} {n} textes", r or "ok"); pg.close()
    nav.close()
