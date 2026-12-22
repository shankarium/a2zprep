// Writes tools/school/senior/onemark.json: the chapter-practice questions of the Class 11 and 12 science banks. Run from the repo root: node tools/school/onemark_senior.mjs
import fs from 'fs';
global.window=global;global.document={addEventListener(){},querySelector(){return null},querySelectorAll(){return[]}};
const ev=(0,eval);ev(fs.readFileSync('school/mlib.js','utf8'));const O={};
for(const c of [11,12])for(const [k,s] of [['p','physics'],['c','chemistry'],['m','maths'],['b','biology']]){
 const cap=[],B0=ML.B;ML.B=(lv,L)=>{cap.push(L);return B0(lv,L)};const before=new Set(Object.keys(global));ev(fs.readFileSync(`school/sr${c}${k}.js`,'utf8'));ML.B=B0;
 const V=Object.keys(global).find(x=>!before.has(x));const ch=Object.keys(global[V]);const L=O[`${c}-${s}`]=[];
 cap.forEach((x,i)=>x.forEach((l,v)=>l.forEach(q=>L.push({c:ch[i],l:v,q:String(q[0]),a:String(q[1]),w:(q[2]||[]).map(String),s:String(q[3]||'')}))));
 console.log(c,s,L.length,cap.length,ch.length)}
fs.writeFileSync('tools/school/senior/onemark.json',JSON.stringify(O));
