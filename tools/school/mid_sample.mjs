// Writes tools/school/mid.json: questions of the Class 6 to 9 chapter practice, for the full practice papers. Run from the repo root: node tools/school/mid_sample.mjs
import fs from 'fs';
global.window=global;global.document={addEventListener(){},querySelector(){return null},querySelectorAll(){return[]}};
const ev=(0,eval);ev(fs.readFileSync('school/mlib.js','utf8'));
let seed=7;Math.random=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
const O={};let odd=0;
for(const c of [6,7,8,9])for(const k of ['m','s']){
 const b=new Set(Object.keys(global));ev(fs.readFileSync(`school/c${c}${k}.js`,'utf8'));const V=Object.keys(global).find(x=>!b.has(x));const B=global[V];const L=O[c+k]=[];
 for(const ch in B){const seen=new Set();for(let l=0;l<3;l++)for(let i=0;i<(k==='m'?14:60);i++){const q=B[ch].gen(l);if(!q||seen.has(q.q)||!q.opts||new Set(q.opts.map(String)).size<4||/<svg/.test(q.q+q.opts))continue;if(q.opts.some(o=>/'$/.test(o)))odd++;seen.add(q.q);L.push({c:ch,l,q:String(q.q),a:String(q.ans),o:q.opts.map(String),s:String(q.sol||'')})}}
 console.log(c,k,L.length)}
console.log('odd',odd);fs.writeFileSync('tools/school/mid.json',JSON.stringify(O));
