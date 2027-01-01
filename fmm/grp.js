// GRP helper for the browser pane on facebook.com (acts only as the FMM Page). Facebook wipes localStorage, so use sessionStorage (same tab):
// sessionStorage.fmm = JSON {done:[group names already posted today], photo:url, video:url, ok:["name" of every group in content/fb_groups.json], caps:[..], vcaps:[..], g:<this file>}
// On each group page: const S=JSON.parse(sessionStorage.fmm);window.R=null;new Function('S','a','return (async()=>{'+S.g+'})()')(S,{kind:'photo'|'video',cap}).then(x=>window.R=x,e=>window.R='ERR '+e)
// then read window.R. The pane must be on this tab: take 2 tiny screenshots ~15 s after start, or the group list never draws (28 Dec). Photo = host + 9 groups; list can load for 30 s. Good hosts: eafc24, fcmobilevn, 1573453493082183, 1690727485089667.
// 1 Jan: Facebook can refuse new Function (EvalError, CSP). Then paste this file's code straight into the javascript tool, wrapped in (async()=>{...})() with S and a set above it.
const w=ms=>new Promise(r=>setTimeout(r,ms)),lab=x=>(x.getAttribute('aria-label')||x.innerText||'').trim();
const dlg=()=>[...document.querySelectorAll('[role=dialog]')].find(x=>x.innerText.startsWith('Create post'));
const host=()=>document.title.replace(/\(\d+\+?\) /,'').split('|')[0].trim();
if(a.kind=='photo'&&S.done.includes(host()))return 'HOST DONE '+host();
let b;for(let i=0;i<30&&!b;i++){await w(500);b=[...document.querySelectorAll('div[role=main] [role=button]')].find(x=>/Write something/.test(x.innerText))}
if(!b)return 'NOCOMPOSER '+host();
b.click();let d;for(let i=0;i<24&&!(d&&d.querySelector('input[type=file]')&&/FC Mobile Mania/.test(d.innerText));i++){await w(500);d=dlg()}
if(!d||!/FC Mobile Mania/.test(d.innerText))return 'NOT THE PAGE';
const v=a.kind=='video',r=await fetch(v?S.video:S.photo),dt=new DataTransfer();if(!r.ok)return 'FETCH '+r.status;
dt.items.add(new File([await r.blob()],v?'stop.mp4':'vote.jpg',{type:v?'video/mp4':'image/jpeg'}));
const f=d.querySelector('input[type=file]');f.files=dt.files;f.dispatchEvent(new Event('change',{bubbles:true}));await w(5000);
d=dlg();const tb=d.querySelector('[role=textbox][contenteditable=true]');tb.focus();document.execCommand('insertText',false,a.cap);await w(1000);
if(!tb.innerText.includes(a.cap.slice(0,20)))return 'NOTEXT';
let got=[],total=0;
if(!v){
  const all=()=>[...document.querySelectorAll('input[type=checkbox]')];
  [...dlg().querySelectorAll('[role=button],[aria-label]')].find(x=>lab(x)=='Add groups').click();
  for(let i=0;i<70&&!all().length;i++)await w(500);
  if(!all().length)return 'NO GROUP LIST';
  const nm=c=>{let r=c;for(let j=0;j<10&&!/\n/.test(r.innerText||'');j++)r=r.parentElement;return (r.innerText||'').split('\n')[0].trim()};
  for(let k=0;k<12;k++){const c=all();c[c.length-1].scrollIntoView();await w(900)}
  total=all().length;const left={};S.done.forEach(n=>left[n]=(left[n]||0)+1);S.skip=[];
  for(const c of all()){const n=nm(c);if(got.length>=9)break;
    if(/BDFC|FCMBD|FMBD/i.test(n)||c.disabled)continue;
    if(!S.ok.includes(n))continue; // 30 Dec: the list also offers groups the Page has not joined
    if(left[n]){left[n]--;continue} if(n==host())continue;
    c.click();await w(300);if(c.checked)got.push(n)}
  [...document.querySelectorAll('[role=button],[aria-label]')].filter(x=>lab(x)=='Done'&&x.offsetParent).pop().click();await w(1500);
}
if(!v){S.done.push(host(),...got);sessionStorage.fmm=JSON.stringify(S)}  // before Post: 'STILL OPEN' posts too (28 Dec: 9 groups got it twice)
[...dlg().querySelectorAll('[role=button]')].find(x=>lab(x)=='Post').click();
let open=1;for(let q=0;q<40&&open;q++){await w(1000);open=dlg()}
if(open)return 'STILL OPEN '+host();
return 'posted '+total+' | '+host()+' + '+JSON.stringify(got);
