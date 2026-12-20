"""Holidays for the TV welcome screens: every US federal holiday plus Easter, Valentine's, St. Patrick's,
Mother's Day, Father's Day and Halloween, each with its own greeting and a fun animated character or scene.
Solemn days (MLK Day, Memorial Day, Veterans Day) get respectful visuals: doves, flags, poppies, stars.
Usage: patch(html, lite) -> html.  lite=True for the Pi Zero 2 W (fewer moving pieces, no blur)."""
import json, re

TEXT = {
 'valentine': ['Happy Valentine\u2019s Day,', 'love is in the mountain air'],
 'mlk': ['Welcome,', 'honoring Dr. Martin Luther King Jr. today'],
 'presidents': ['Happy Presidents\u2019 Day,', 'enjoy the long weekend'],
 'stpat': ['Happy St. Pat\u2019s Day,', 'feeling lucky in the mountains'],
 'easter': ['Happy Easter,', 'hop on out and find the eggs!'],
 'mothers': ['Happy Mother\u2019s Day,', 'to every mom in the house'],
 'memorial': ['Welcome,', 'remembering those who gave all \u00b7 Memorial Day'],
 'juneteenth': ['Happy Juneteenth,', 'celebrating freedom'],
 'fathers': ['Happy Father\u2019s Day,', 'to every dad in the house'],
 'labor': ['Happy Labor Day,', 'kick back, you earned it'],
 'fallday': ['Happy long weekend,', 'enjoy the fall colors'],
 'halloween': ['Happy Halloween,', 'spooky season in the mountains'],
 'veterans': ['Welcome,', 'thank you to all who served \u00b7 Veterans Day'],
 'thanks': ['Happy Thanksgiving,', 'so grateful you\u2019re here'],
}
OPTIONS = [('guest', "Today's guests"), ('birthday', 'Birthday'), ('ny', "New Year's"), ('mlk', 'MLK Day'),
           ('valentine', "Valentine's Day"), ('presidents', "Presidents' Day"), ('stpat', "St. Patrick's Day"),
           ('easter', 'Easter'), ('mothers', "Mother's Day"), ('memorial', 'Memorial Day'), ('fathers', "Father's Day"),
           ('juneteenth', 'Juneteenth'), ('july4', '4th of July'), ('labor', 'Labor Day'),
           ('fallday', 'Columbus / Indigenous Peoples\u2019 Day'), ('halloween', 'Halloween'), ('veterans', 'Veterans Day'),
           ('thanks', 'Thanksgiving'), ('xmas', 'Christmas')]

CSS = r'''<style>
/* ===== holidays ===== */
#holf{position:absolute;inset:0;pointer-events:none;z-index:5;overflow:hidden}
#occ svg,#holf svg{overflow:visible}
.rise{position:absolute;bottom:-140px;animation:riseU linear infinite}
@keyframes riseU{0%{transform:translate(0,0) rotate(-8deg)}50%{transform:translate(50px,-640px) rotate(8deg)}100%{transform:translate(-20px,-1300px) rotate(-6deg)}}
.fall{position:absolute;top:-80px;animation:fallD linear infinite}
@keyframes fallD{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(var(--dx,80px),1200px) rotate(var(--rot,540deg))}}
.cross{position:absolute;left:0;animation:crossX linear infinite}
@keyframes crossX{0%{transform:translateX(-260px)}100%{transform:translateX(2200px)}}
.cross.rtl{animation-name:crossXr}
@keyframes crossXr{0%{transform:translateX(2200px) scaleX(-1)}100%{transform:translateX(-260px) scaleX(-1)}}
.flap{animation:flap .5s ease-in-out infinite alternate;transform-origin:50% 50%}
@keyframes flap{to{transform:scaleY(.35)}}
.bob{animation:bobY 3s ease-in-out infinite alternate}
@keyframes bobY{to{transform:translateY(-22px)}}
.sway{transform-origin:50% 100%;animation:swayR 3.4s ease-in-out infinite alternate}
@keyframes swayR{0%{transform:rotate(-5deg)}100%{transform:rotate(5deg)}}
.tw{animation:twk2 2.6s ease-in-out infinite}
@keyframes twk2{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.7)}}
/* Easter bunny hopping across the bottom */
.walk{position:absolute;bottom:4px;left:0;animation:walkX linear infinite}
@keyframes walkX{0%{transform:translateX(-200px)}100%{transform:translateX(2150px)}}
.hopb{animation:hopB .9s infinite}
@keyframes hopB{0%{transform:translateY(0) scale(1.06,.92);animation-timing-function:ease-out}20%{transform:translateY(0) scale(1)}55%{transform:translateY(-80px) rotate(-6deg);animation-timing-function:ease-in}100%{transform:translateY(0) scale(1.06,.92)}}
.wad{transform-origin:50% 100%;animation:wad .6s ease-in-out infinite alternate}
@keyframes wad{0%{transform:rotate(-6deg)}100%{transform:rotate(6deg) translateY(-4px)}}
.egg{position:absolute;bottom:6px;transform-origin:50% 100%;animation:swayR 2.6s ease-in-out infinite alternate}
/* fish jumping out of the pond (Father's Day) */
.fishj{position:absolute;left:640px;bottom:30px;animation:fjx 4s linear infinite}
.fishj>svg{animation:fjy 4s infinite}
@keyframes fjx{0%,30%{transform:translateX(0);opacity:0}31%{opacity:1}69%{opacity:1}70%,100%{transform:translateX(240px);opacity:0}}
@keyframes fjy{0%,30%{transform:translateY(0) rotate(-50deg);animation-timing-function:ease-out}50%{transform:translateY(-200px) rotate(0);animation-timing-function:ease-in}70%,100%{transform:translateY(0) rotate(60deg)}}
.ring{position:absolute;bottom:22px;width:90px;height:20px;border:3px solid rgba(220,240,255,.8);border-radius:50%;opacity:0;animation:ring 4s ease-out infinite}
@keyframes ring{0%,29%{opacity:0;transform:scale(.3)}31%{opacity:1}45%{opacity:0;transform:scale(1.5)}69%{opacity:0;transform:scale(.3)}71%{opacity:1}85%,100%{opacity:0;transform:scale(1.5)}}
/* flowers growing (Mother's Day) */
.flw{position:absolute;bottom:0;transform-origin:50% 100%;animation:grow 2.4s ease-out both,swayR 3.6s ease-in-out 2.4s infinite alternate}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.bfly{position:absolute;animation:bfly 18s ease-in-out infinite}
.bfly .w{transform-origin:50% 50%;animation:bw .25s ease-in-out infinite alternate}
@keyframes bw{to{transform:scaleX(.25)}}
@keyframes bfly{0%{transform:translate(0,0)}25%{transform:translate(240px,-160px)}50%{transform:translate(460px,-40px)}75%{transform:translate(220px,-260px)}100%{transform:translate(0,0)}}
/* waving flag: vertical strips move in a wave */
.flag{position:absolute}
.flag .st{position:absolute;top:0;height:100%;overflow:hidden;animation:wave 2.2s ease-in-out infinite}
@keyframes wave{0%,100%{transform:translateY(0)}50%{transform:translateY(12px)}}
/* hammock (Labor Day) */
.ham{transform-origin:50% 0;animation:hamS 3.2s ease-in-out infinite alternate}
@keyframes hamS{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}
.zz{position:absolute;font:800 30px Inter,sans-serif;color:var(--cr);opacity:0;animation:zz 4s ease-out infinite}
@keyframes zz{0%{opacity:0;transform:translate(0,0) scale(.6)}20%{opacity:1}100%{opacity:0;transform:translate(40px,-120px) scale(1.3)}}
.glowp{filter:drop-shadow(0 0 14px rgba(255,150,40,.9))}
.rainbow{position:absolute;left:1000px;top:150px;opacity:.85}
.sleigh{top:70px}
</style>
'''

JS = r'''
/* ===== holidays: greetings + characters ===== */
const HOL_TEXT=__TEXT__;Object.assign(OCC_TEXT,HOL_TEXT);
const LITE=__LITE__;const NN=n=>LITE?Math.ceil(n/2.5):n;
const R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0];
const svgw=(w,h,body,vb)=>'<svg width="'+w+'" height="'+h+'" viewBox="'+(vb||('0 0 '+w+' '+h))+'">'+body+'</svg>';
const HEART=c=>svgw(54,50,'<path d="M27 48C10 34 2 25 2 15 2 7 8 2 15 2c5 0 9 3 12 7 3-4 7-7 12-7 7 0 13 5 13 13 0 10-8 19-25 33z" fill="'+c+'"/><path d="M13 10q-5 3-4 9" stroke="#fff" stroke-width="3" fill="none" opacity=".55" stroke-linecap="round"/>');
const SHAM=c=>svgw(46,50,'<g fill="'+c+'"><circle cx="23" cy="12" r="10"/><circle cx="12" cy="26" r="10"/><circle cx="34" cy="26" r="10"/></g><path d="M23 26q2 14 8 22" stroke="'+c+'" stroke-width="4" fill="none" stroke-linecap="round"/>');
const LEAF=c=>svgw(40,40,'<path d="M20 2C30 10 36 18 34 28c-6-2-10 0-14 10-4-10-8-12-14-10C4 18 10 10 20 2z" fill="'+c+'"/><path d="M20 8v30" stroke="rgba(0,0,0,.25)" stroke-width="2"/>');
const STAR=(c,s)=>svgw(s,s,'<path d="M50 4l13 30 33 3-25 22 8 33-29-18-29 18 8-33L4 37l33-3z" fill="'+c+'"/>','0 0 100 100');
const BURST=(c,s)=>svgw(s,s,'<path d="M50 0l9 28 29-9-18 24 25 17-30 3 3 30-18-24-18 24 3-30-30-3 25-17-18-24 29 9z" fill="'+c+'"/><path d="M50 30l5 12 13 1-10 8 3 13-11-7-11 7 3-13-10-8 13-1z" fill="#fff"/>','0 0 100 100');
const POPPY=s=>svgw(s,s*1.6,'<path d="M50 60v95" stroke="#3f6b35" stroke-width="5"/><g fill="#d6332b"><circle cx="34" cy="40" r="22"/><circle cx="66" cy="40" r="22"/><circle cx="50" cy="24" r="22"/><circle cx="50" cy="54" r="20"/></g><circle cx="50" cy="40" r="10" fill="#1d1d1d"/>','0 0 100 160');
const EGG=(c1,c2)=>svgw(46,58,'<ellipse cx="23" cy="31" rx="20" ry="26" fill="'+c1+'"/><path d="M4 26l6-5 6 5 7-5 7 5 7-5 5 4M4 38l6 5 6-5 7 5 7-5 7 5 5-4" stroke="'+c2+'" stroke-width="3.5" fill="none" stroke-linejoin="round"/>');
const BUNNY=svgw(130,120,'<ellipse cx="66" cy="78" rx="38" ry="30" fill="#fbf7f2"/><circle cx="28" cy="74" r="10" fill="#fff"/>'
 +'<circle cx="98" cy="54" r="22" fill="#fbf7f2"/><path d="M90 36c-6-22-2-34 5-34s8 14 2 35M104 36c2-22 10-32 16-30s2 16-8 34" fill="#fbf7f2"/>'
 +'<path d="M93 34c-3-14-1-24 3-24M108 34c3-14 8-21 11-20" stroke="#f3b6c4" stroke-width="5" stroke-linecap="round" fill="none"/>'
 +'<circle cx="106" cy="52" r="3.5" fill="#2b2b2b"/><circle cx="119" cy="60" r="4" fill="#f08aa0"/><path d="M50 102q14 6 30 0M86 100q8 6 18 0" stroke="#e4ddd2" stroke-width="7" stroke-linecap="round"/>');
const BASKET=svgw(70,56,'<path d="M8 24h54l-6 30H14z" fill="#b8844a"/><path d="M10 34h50M12 44h46" stroke="#8a5f32" stroke-width="3"/><path d="M14 24q21-30 42 0" stroke="#8a5f32" stroke-width="4" fill="none"/>'
 +'<ellipse cx="24" cy="21" rx="7" ry="9" fill="#9ad3f5"/><ellipse cx="36" cy="19" rx="7" ry="9" fill="#f7c6e0"/><ellipse cx="47" cy="21" rx="7" ry="9" fill="#fde68a"/>');
const TURKEY=svgw(150,140,'<g transform="translate(70 70)">'+[...Array(7)].map((_,i)=>'<ellipse cx="0" cy="-42" rx="15" ry="42" fill="'+['#c0392b','#e67e22','#f1c40f','#8e5a2b','#e67e22','#c0392b','#f1c40f'][i]+'" transform="rotate('+(-75+i*25)+')"/>').join('')+'</g>'
 +'<ellipse cx="70" cy="86" rx="34" ry="30" fill="#7a4a24"/><circle cx="96" cy="58" r="15" fill="#8e5a2b"/><circle cx="101" cy="55" r="3.5" fill="#fff"/><circle cx="102" cy="55" r="1.8" fill="#222"/>'
 +'<path d="M110 60l12 4-12 4z" fill="#f1a43c"/><path d="M106 66q4 12-2 16" stroke="#d63a2f" stroke-width="6" stroke-linecap="round" fill="none"/>'
 +'<path d="M60 114v20M80 114v20M54 134h12M74 134h12" stroke="#f1a43c" stroke-width="5" stroke-linecap="round"/>');
const FISH=svgw(90,44,'<ellipse cx="40" cy="22" rx="30" ry="15" fill="#5aa0c8"/><path d="M66 22l22-14v28z" fill="#3f86b0"/><circle cx="22" cy="18" r="4" fill="#fff"/><circle cx="21" cy="18" r="2" fill="#123"/><path d="M34 12q8 10 0 20" stroke="#cfe6f3" stroke-width="3" fill="none"/>');
const DOVE=svgw(110,70,'<path d="M10 40q30-6 56 0 16-6 30-22-2 18-16 30 6 10 0 18-16-12-40-10-22 0-30-16z" fill="#fff"/><circle cx="88" cy="24" r="3" fill="#333"/><path d="M98 22l10 2-10 4z" fill="#f2c464"/>'
 +'<g class="flap"><path d="M40 38q-6-30 16-36 4 20-6 36z" fill="#eef3f8"/></g><path d="M18 22q10 2 10 12" stroke="#3f6b35" stroke-width="2" fill="none"/>');
const BAT=svgw(90,44,'<g class="flap"><path d="M45 18q-14-16-30-8-6 2-14 14 10-4 14 4 6-8 12 0 6-6 10 2 4-10 8-12M45 18q14-16 30-8 6 2 14 14-10-4-14 4-6-8-12 0-6-6-10 2-4-10-8-12" fill="#1c1626"/></g><ellipse cx="45" cy="22" rx="8" ry="10" fill="#1c1626"/><circle cx="42" cy="19" r="1.6" fill="#f2c464"/><circle cx="48" cy="19" r="1.6" fill="#f2c464"/>');
const GHOST=svgw(110,130,'<path d="M10 120V55a45 45 0 0 1 90 0v65l-15-12-15 12-15-12-15 12-15-12z" fill="#f6f4ff" opacity=".95"/><ellipse cx="40" cy="55" rx="8" ry="11" fill="#222"/><ellipse cx="70" cy="55" rx="8" ry="11" fill="#222"/><ellipse cx="55" cy="82" rx="10" ry="7" fill="#222"/>');
const PUMPKIN=s=>svgw(s,s*.86,'<path d="M50 14q4-12 12-12" stroke="#3f6b35" stroke-width="6" fill="none" stroke-linecap="round"/><g fill="#e8781e"><ellipse cx="30" cy="52" rx="26" ry="32"/><ellipse cx="70" cy="52" rx="26" ry="32"/><ellipse cx="50" cy="52" rx="26" ry="34"/></g>'
 +'<g fill="#ffd34d" class="tw"><path d="M28 40l10 8H22zM72 40l6 8H62zM28 64q22 14 44 0l-6 10-6-6-6 8-6-8-6 8-6-8z"/></g>','0 0 100 86');
const SLEIGH=svgw(420,90,'<g fill="#1a2233">'+[0,70,140].map(x=>'<path d="M'+x+' 50q10-14 28-14l14-10-4 12q12 4 12 14l-8 16h-4l2-12h-20l-6 12h-4l4-14q-14-2-14-4z"/><path d="M'+(x+38)+' 26l-6-14M'+(x+42)+' 26l2-16" stroke="#1a2233" stroke-width="3"/>').join('')
 +'<path d="M230 30h120q14 0 14 20v6H240q-14 0-14-12z"/><path d="M226 66h150q10 0 14-8" stroke="#1a2233" stroke-width="4" fill="none"/><circle cx="300" cy="22" r="14"/><path d="M200 44h30" stroke="#1a2233" stroke-width="2"/></g>'
 +'<circle cx="306" cy="12" r="5" fill="#d63a2f"/>');
const FLAG=(w,h)=>{const st=13,n=12;let s='';for(let i=0;i<n;i++){const x=i*w/n;
  let body='';for(let k=0;k<st;k++)body+='<rect x="0" y="'+(k*h/st)+'" width="'+w+'" height="'+(h/st+.5)+'" fill="'+(k%2?'#f6f0e2':'#c8312a')+'"/>';
  body+='<rect x="0" y="0" width="'+(w*.4)+'" height="'+(h*7/13)+'" fill="#2a3f7a"/>';for(let r=0;r<4;r++)for(let c=0;c<5;c++)body+='<circle cx="'+(w*.4/5*(c+.5))+'" cy="'+(h*7/13/4*(r+.5))+'" r="'+(h/40)+'" fill="#fff"/>';
  s+='<div class="st" style="left:'+x+'px;width:'+(w/n+1)+'px;animation-delay:-'+(i*.16).toFixed(2)+'s"><svg width="'+w+'" height="'+h+'" style="margin-left:-'+x+'px">'+body+'</svg></div>'}
 return '<div class="flag" style="left:1120px;top:170px;width:'+w+'px;height:'+h+'px">'+s+'</div><div style="position:absolute;left:1112px;top:150px;width:8px;height:420px;background:#c9c2b2;border-radius:4px"></div><div style="position:absolute;left:1106px;top:140px;width:20px;height:20px;border-radius:50%;background:#f2c464"></div>'};
const rainUp=(mk,n,cols,x0,x1)=>{let h='';for(let i=0;i<NN(n);i++)h+='<i class="rise" style="left:'+(R(x0,x1)|0)+'px;animation-duration:'+R(16,26).toFixed(1)+'s;animation-delay:-'+R(0,26).toFixed(1)+'s">'+mk(pick(cols))+'</i>';return h};
const rainDown=(mk,n,cols)=>{let h='';for(let i=0;i<NN(n);i++)h+='<i class="fall" style="left:'+(R(0,1900)|0)+'px;--dx:'+(R(-160,160)|0)+'px;--rot:'+(R(180,720)|0)+'deg;animation-duration:'+R(9,16).toFixed(1)+'s;animation-delay:-'+R(0,16).toFixed(1)+'s">'+mk(pick(cols))+'</i>';return h};
const skyStars=(cols,n)=>{let h='';for(let i=0;i<NN(n);i++)h+='<i class="tw" style="position:absolute;left:'+(R(1010,1460)|0)+'px;top:'+(R(40,480)|0)+'px;animation-delay:-'+R(0,2.6).toFixed(1)+'s">'+STAR(pick(cols),R(22,46)|0)+'</i>';return h};
const crossers=(svg,n,y0,y1,dur,rtl)=>{let h='';for(let i=0;i<NN(n);i++)h+='<div class="cross'+(rtl?' rtl':'')+'" style="top:'+(R(y0,y1)|0)+'px;animation-duration:'+R(dur*.8,dur*1.2).toFixed(1)+'s;animation-delay:-'+R(0,dur).toFixed(1)+'s">'+svg+'</div>';return h};
const HOL={
 valentine:{back:()=>rainUp(HEART,16,['#e2485c','#f27fa0','#ffb3c6','#c8314a'],620,1880),front:()=>''},
 mlk:{back:()=>crossers(DOVE,4,40,420,30,false),front:()=>''},
 presidents:{back:()=>FLAG(300,180)+skyStars(['#f6f0e2','#f2c464'],8),front:()=>''},
 stpat:{back:()=>svgw(520,280,'<g fill="none" stroke-width="22">'+['#e74c3c','#f39c12','#f1c40f','#2ecc71','#3498db','#8e44ad'].map((c,i)=>'<path d="M'+(20+i*22)+' 270a'+(240-i*22)+' '+(240-i*22)+' 0 0 1 '+(480-i*44)+' 0" stroke="'+c+'"/>').join('')+'</g>').replace('<svg','<svg class="rainbow"'),
   front:()=>rainDown(SHAM,20,['#2e9e4f','#3fbf62','#1f7a3a'])+'<div style="position:absolute;left:600px;bottom:4px">'+svgw(150,110,'<ellipse cx="75" cy="40" rx="60" ry="16" fill="#f2c464"/><circle cx="50" cy="32" r="10" fill="#ffd966"/><circle cx="80" cy="28" r="10" fill="#ffd966"/><circle cx="100" cy="36" r="9" fill="#ffd966"/><path d="M15 44h120l-12 56q-48 16-96 0z" fill="#1d1d1d"/><path d="M10 44h130" stroke="#333" stroke-width="10" stroke-linecap="round"/>')+'</div>'},
 easter:{back:()=>{let w='M0 16',b='';const C=['#9ad3f5','#f7c6e0','#fde68a','#c8f0c0','#d9c6f5'];for(let k=0;k<10;k++){const x0=k*192;w+=' Q'+(x0+96)+' 66 '+(x0+192)+' 16'}
   for(let k=0;k<10;k++)for(let j=1;j<=4;j++){const t=j/5,x=k*192+192*t,y=16+2*(1-t)*t*50;b+='<i class="sway" style="position:absolute;left:'+(x-15|0)+'px;top:'+(y|0)+'px">'+EGG(C[(k*4+j)%5],'#fff').replace('width="46" height="58"','width="30" height="38"')+'</i>'}
   return '<svg style="position:absolute;left:0;top:0" width="1920" height="100"><path d="'+w+'" fill="none" stroke="#f6f0e2" stroke-width="3"/></svg>'+b},
  front:()=>{const C=[['#9ad3f5','#fff'],['#f7c6e0','#e2485c'],['#fde68a','#e67e22'],['#c8f0c0','#2e9e4f'],['#d9c6f5','#8e44ad']];let e='';
   [600,690,800,930,1040,1230,1300,1170].slice(0,LITE?5:8).forEach((x,i)=>{const c=C[i%5];e+='<i class="egg" style="left:'+x+'px;animation-delay:-'+(i*.4)+'s">'+EGG(c[0],c[1])+'</i>'});
   return e+'<i class="egg" style="left:1130px;bottom:2px">'+BASKET+'</i><div class="walk" style="animation-duration:15s"><div class="hopb">'+BUNNY+'</div></div>'+(LITE?'':'<div class="walk" style="animation-duration:15s;animation-delay:-7.5s"><div class="hopb" style="animation-delay:-.3s;transform-origin:50% 100%">'+BUNNY.replace('width="130" height="120"','width="96" height="88"')+'</div></div>')}},
 mothers:{back:()=>{let h='';const C=['#f7a8c4','#fde68a','#c7b6f5','#9ad3f5'];for(let i=0;i<NN(5);i++){const c=pick(C);h+='<div class="bfly" style="left:'+(R(1010,1300)|0)+'px;top:'+(R(150,460)|0)+'px;animation-delay:-'+R(0,18).toFixed(1)+'s;animation-duration:'+R(14,22).toFixed(1)+'s"><svg width="44" height="36" viewBox="0 0 44 36"><g class="w"><path d="M22 18C10 0 0 4 2 14s14 6 20 4zM22 18C34 0 44 4 42 14s-14 6-20 4zM22 18c-12 4-16 14-10 16s10-8 10-16zM22 18c12 4 16 14 10 16s-10-8-10-16z" fill="'+c+'"/></g><path d="M22 8v22" stroke="#3a2b1f" stroke-width="3" stroke-linecap="round"/></svg></div>'}return h},
  front:()=>{let h='';const C=['#f27fa0','#fde68a','#c7b6f5','#f6f0e2','#f7a35c','#e2485c'];for(let i=0;i<(LITE?8:16);i++){const x=560+i*(LITE?150:80)+R(-14,14),hh=R(70,130)|0,c=pick(C);
   h+='<div class="flw" style="left:'+(x|0)+'px;animation-delay:'+(i*.08).toFixed(2)+'s,'+(2.4+i*.1).toFixed(2)+'s">'+svgw(50,hh,'<path d="M25 '+hh+'V30" stroke="#3f8a3a" stroke-width="4"/><path d="M25 '+(hh-24)+'q-16-4-18-16 14 0 18 16z" fill="#4fa86a"/><g fill="'+c+'"><circle cx="25" cy="12" r="10"/><circle cx="13" cy="24" r="10"/><circle cx="37" cy="24" r="10"/><circle cx="18" cy="38" r="10"/><circle cx="32" cy="38" r="10"/></g><circle cx="25" cy="27" r="7" fill="#f2c464"/>','0 -4 50 '+(hh+4))+'</div>'}return h}},
 memorial:{back:()=>FLAG(300,180),front:()=>{let h='';for(let i=0;i<(LITE?7:14);i++)h+='<div class="sway" style="position:absolute;bottom:0;left:'+(560+i*(LITE?160:84)+R(-10,10)|0)+'px;animation-delay:-'+R(0,3).toFixed(1)+'s">'+POPPY(R(44,62)|0)+'</div>';return h}},
 fathers:{back:()=>'',front:()=>'<div style="position:absolute;left:560px;bottom:0">'+svgw(420,60,'<ellipse cx="210" cy="40" rx="200" ry="22" fill="#3f7ea8"/><ellipse cx="210" cy="36" rx="180" ry="14" fill="#5aa0c8"/>')+'</div>'
   +'<div class="fishj">'+FISH+'</div><i class="ring" style="left:640px"></i><i class="ring" style="left:880px;animation-delay:0s"></i>'
   +'<div class="fishj" style="left:880px;animation-delay:-2s;animation-direction:reverse"><div style="transform:scaleX(-1)">'+FISH+'</div></div>'},
 juneteenth:{back:()=>{let h='';for(let i=0;i<NN(8);i++)h+='<i class="tw" style="position:absolute;left:'+(R(1010,1440)|0)+'px;top:'+(R(40,470)|0)+'px;animation-delay:-'+R(0,2.6).toFixed(1)+'s">'+BURST(pick(['#f6f0e2','#d63a2f','#4d79c7']),R(40,80)|0)+'</i>';return h},
   front:()=>rainDown(c=>svgw(12,18,'<rect width="12" height="18" rx="2" fill="'+c+'"/>'),26,['#d63a2f','#f6f0e2','#2f5fa8'])},
 labor:{back:()=>'',front:()=>'<div style="position:absolute;left:560px;bottom:0">'+svgw(420,190,'<path d="M30 190V40M390 190V40" stroke="#6b4a2e" stroke-width="14" stroke-linecap="round"/><circle cx="30" cy="38" r="40" fill="#3f8a3a"/><circle cx="390" cy="38" r="40" fill="#3f8a3a"/>')+'</div>'
   +'<div class="ham" style="position:absolute;left:600px;top:930px;width:340px;height:120px">'+svgw(340,120,'<path d="M0 0q170 150 340 0" stroke="#e8d2a8" stroke-width="6" fill="none"/><path d="M8 6q162 140 324 0l-8 14q-154 122-308 0z" fill="#d63a2f" opacity=".9"/><path d="M40 30q130 100 260 0" stroke="#f6f0e2" stroke-width="5" fill="none"/>'
    +'<g transform="translate(120 40)"><ellipse cx="50" cy="30" rx="48" ry="20" fill="#8e5a2b"/><circle cx="104" cy="16" r="20" fill="#8e5a2b"/><circle cx="96" cy="0" r="7" fill="#8e5a2b"/><circle cx="114" cy="0" r="7" fill="#8e5a2b"/><path d="M98 16h14" stroke="#222" stroke-width="3" stroke-linecap="round"/><rect x="94" y="10" width="22" height="8" rx="4" fill="#222"/></g>')+'</div>'
   +'<i class="zz" style="left:860px;top:900px">z</i><i class="zz" style="left:880px;top:890px;animation-delay:1.3s">z</i><i class="zz" style="left:900px;top:880px;animation-delay:2.6s">Z</i>'},
 fallday:{back:()=>'',front:()=>rainDown(LEAF,24,['#d9653f','#f2c464','#b5482c','#e8a33d','#8a9a3c'])},
 halloween:{back:()=>crossers(BAT,6,40,460,14,false)+crossers(BAT,3,60,380,18,true)+'<div class="bob" style="position:absolute;left:1190px;top:250px">'+GHOST+'</div>',
   front:()=>[600,700,820].map((x,i)=>'<div class="glowp" style="position:absolute;left:'+x+'px;bottom:2px">'+PUMPKIN([90,70,100][i])+'</div>').join('')},
 veterans:{back:()=>FLAG(300,180)+skyStars(['#f6f0e2','#f2c464','#c8312a'],8),front:()=>''},
 thanks:{back:()=>'',front:()=>rainDown(LEAF,LITE?14:22,['#d9653f','#f2c464','#b5482c','#e8a33d'])+'<div class="walk" style="animation-duration:26s"><div class="wad">'+TURKEY+'</div></div>'},
 xmas:{back:()=>'',front:()=>''},
};
/* Santa's sleigh crosses the sky at Christmas, behind the panels */
/* anything that falls (shamrocks, leaves, confetti) goes behind the panels so it never crosses a QR code */
const FALLS=/<i class="fall"[\s\S]*?<\/svg><\/i>/g;
window.holBack=o=>{if(o==='xmas')return '<div class="cross sleigh" style="animation-duration:28s">'+SLEIGH+'</div>';const h=HOL[o];return h?h.back()+(h.front().match(FALLS)||[]).join(''):''};
window.holFront=o=>{const el=document.getElementById('holf');const h=HOL[o];el.innerHTML=h?h.front().replace(FALLS,''):''};
/* which holiday is it? (live TVs): the holiday's own day plus the days that lead into it */
window.holidayFor=d=>{const y=d.getFullYear(),m=d.getMonth(),day=d.getDate(),dow=d.getDay();
 const nth=(mo,wd,n)=>{const f=new Date(y,mo,1).getDay();return 1+((wd-f+7)%7)+7*(n-1)},last=(mo,wd)=>{const l=new Date(y,mo+1,0);return l.getDate()-((l.getDay()-wd+7)%7)};
 const easter=(()=>{const a=y%19,b=Math.floor(y/100),c=y%100,dd=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-dd-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,mm=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*mm+114)/31),da=((h+l-7*mm+114)%31)+1;return new Date(y,mo-1,da)})();
 const inR=(mo,d1,d2)=>m===mo&&day>=d1&&day<=d2;const t=new Date(y,m,day);
 if((m===11&&day>=30)||(m===0&&day===1))return 'ny';
 if(inR(0,nth(0,1,3)-2,nth(0,1,3)))return 'mlk';
 if(inR(1,12,14))return 'valentine';
 if(inR(1,nth(1,1,3)-2,nth(1,1,3)))return 'presidents';
 if(inR(2,15,17))return 'stpat';
 const ed=(t-easter)/864e5;if(ed>=-2&&ed<=0)return 'easter';
 if(inR(4,nth(4,0,2)-1,nth(4,0,2)))return 'mothers';
 if(inR(4,last(4,1)-2,last(4,1)))return 'memorial';
 if(inR(5,nth(5,0,3)-1,nth(5,0,3)))return 'fathers';
 if(inR(5,17,19))return 'juneteenth';
 if(inR(6,2,5))return 'july4';
 if(inR(8,nth(8,1,1)-2,nth(8,1,1)))return 'labor';
 if(inR(9,nth(9,1,2)-2,nth(9,1,2)))return 'fallday';
 if(inR(9,25,31))return 'halloween';
 if(inR(10,9,11))return 'veterans';
 if(inR(10,nth(10,4,4)-1,nth(10,4,4)+3))return 'thanks';
 if(inR(11,18,26))return 'xmas';
 return null};
'''

def patch(s, lite):
    s = s.replace('</main>', CSS + '</main>', 1)
    s = s.replace('<div id="confetti"></div>', '<div id="holf"></div><div id="confetti"></div>', 1)
    assert 'id="holf"' in s
    # occasion picker becomes a drop-down with every holiday
    m = re.search(r'<span>Occasion:</span>(<button data-o=.*?</button>)+', s, re.S)
    assert m, 'picker'
    default = 'guest' if 'data-o="guest"' in m.group(0) else 'none'
    opts = [('none', 'Welcome (no occasion)')] + OPTIONS if default == 'none' else OPTIONS
    if default == 'none':
        opts = [o for o in opts if o[0] != 'guest']
    sel = '<span>Occasion:</span><select id="occsel" aria-label="Occasion">' + ''.join(
        f'<option value="{k}"{" selected" if k == default else ""}>{v}</option>' for k, v in opts) + '</select>'
    s = s[:m.start()] + sel + s[m.end():]
    js = '{'+JS.replace('__TEXT__', json.dumps(TEXT)).replace('__LITE__', 'true' if lite else 'false')+'}\n'
    if lite:   # Pi Zero: hooks into setOcc/occHtml from build_zero_fun.py
        s = s.replace("return ''};\nconst fireworksZ", "return window.holBack?holBack(o):''};\nconst fireworksZ", 1)
        assert "holBack?holBack(o):''};\nconst fireworksZ" in s
        s = s.replace("document.getElementById('confetti').innerHTML=confettiZ(o==='birthday'||o==='ny');",
                      "document.getElementById('confetti').innerHTML=confettiZ(o==='birthday'||o==='ny');if(window.holFront)holFront(o);", 1)
        s = s.replace("document.querySelectorAll('.picker [data-o]').forEach(b=>b.onclick=()=>{setOcc(b.dataset.o);if(b.dataset.o==='ny'||b.dataset.o==='july4'){night=true;setWx()}});",
                      js + "document.getElementById('occsel').onchange=e=>{const o=e.target.value;setOcc(o);if(o==='ny'||o==='july4'||o==='halloween'){night=true;setWx()}};", 1)
        assert "getElementById('occsel').onchange" in s
    else:      # Pi 5: hooks into occHtml2/applyOcc from build_pi5_fun.py
        s = s.replace(" return occHtml(o)};", " return (window.holBack?holBack(o):'')+occHtml(o)};", 1)
        assert "holBack?holBack(o):'')+occHtml(o)" in s
        s = s.replace("confetti(o==='birthday'||o==='ny');fireworks(o);", "confetti(o==='birthday'||o==='ny');fireworks(o);if(window.holFront)holFront(o);", 1)
        assert "holFront(o);" in s
        s = s.replace("document.querySelectorAll('.picker [data-o]').forEach(b=>b.onclick=()=>{occOverride=b.dataset.o==='guest'?null:b.dataset.o;\n if(occOverride==='ny'||occOverride==='july4'){night=true}applyOcc();setWx()});",
                      "document.getElementById('occsel').onchange=e=>{const v=e.target.value;occOverride=v==='guest'?null:v;\n if(v==='ny'||v==='july4'||v==='halloween'){night=true}applyOcc();setWx()};", 1)
        assert "getElementById('occsel').onchange" in s
        s = s.replace("setCab('windy');applyOcc();setWx();", js + "setCab('windy');applyOcc();setWx();", 1)
        assert "window.holidayFor" in s
    s = s.replace('#occ,#fwz,#confetti{', '#occ,#fwz,#confetti,#holf{', 1)
    return s

if __name__ == '__main__':
    for path, lite in [('/home/claude/tvdemo/zero-fun.html', True), ('/home/claude/tvdemo/pi5-max.html', False)]:
        s = patch(open(path).read(), lite)
        open(path, 'w').write(s)
        print('ok', path)
