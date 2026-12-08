/* A2Z Prep free tools. Everything runs in the browser; no file or number leaves the device. */
(function(){
var $=function(s,r){return (r||document).querySelector(s)};
var fmt=function(n,d){d=d==null?2:d;return (Math.round(n*Math.pow(10,d))/Math.pow(10,d)).toLocaleString('en-IN',{maximumFractionDigits:d})};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};

/* ---------- 1. Photo and signature resizer ---------- */
(function(){
  var box=$('[data-tool="resizer"]');if(!box)return;
  var P=JSON.parse($('#rs-presets').textContent),img=null,srcName='image';
  var sel=$('#rs-preset'),W=$('#rs-w'),H=$('#rs-h'),MIN=$('#rs-min'),MAX=$('#rs-max'),FIT=$('#rs-fit'),out=$('#rs-out'),note=$('#rs-note');
  sel.innerHTML=P.map(function(p,i){return '<option value="'+i+'">'+esc(p.n)+'</option>'}).join('');
  var apply=function(){var p=P[+sel.value];W.value=p.w;H.value=p.h;MIN.value=p.min;MAX.value=p.max;note.textContent=p.note||''};
  sel.addEventListener('change',function(){apply();run()});apply();
  [W,H,MIN,MAX,FIT].forEach(function(x){x.addEventListener('change',run)});
  $('#rs-file').addEventListener('change',function(e){
    var f=e.target.files[0];if(!f)return;srcName=f.name.replace(/\.[^.]+$/,'');
    var r=new FileReader();r.onload=function(){var i=new Image();i.onload=function(){img=i;run()};i.src=r.result};r.readAsDataURL(f);
  });
  function toBlob(c,q){return new Promise(function(res){c.toBlob(function(b){res(b)},'image/jpeg',q)})}
  function pad(blob,target){ /* add a JPEG comment segment so the file reaches the minimum size */
    return blob.arrayBuffer().then(function(buf){
      var src=new Uint8Array(buf),need=target-src.length;if(need<=0)return blob;
      var parts=[src.slice(0,2)];
      while(need>0){var len=Math.min(65533,Math.max(need,4)-2);var seg=new Uint8Array(len+2+2);seg[0]=0xFF;seg[1]=0xFE;seg[2]=((len+2)>>8)&255;seg[3]=(len+2)&255;for(var k=4;k<seg.length;k++)seg[k]=32;parts.push(seg);need-=seg.length}
      parts.push(src.slice(2));return new Blob(parts,{type:'image/jpeg'});
    });
  }
  function run(){
    if(!img){out.innerHTML='<p class="muted">Choose a photo or signature image to start.</p>';return}
    var w=Math.max(20,+W.value||img.width),h=Math.max(20,+H.value||img.height),mn=(+MIN.value||0)*1024,mx=(+MAX.value||10000)*1024;
    var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);
    var sr=img.width/img.height,dr=w/h,sx=0,sy=0,sw=img.width,sh=img.height,dx=0,dy=0,dw=w,dh=h;
    if(FIT.value==='crop'){if(sr>dr){sw=img.height*dr;sx=(img.width-sw)/2}else{sh=img.width/dr;sy=(img.height-sh)/2}}
    else{if(sr>dr){dh=w/sr;dy=(h-dh)/2}else{dw=h*sr;dx=(w-dw)/2}}
    x.imageSmoothingQuality='high';x.drawImage(img,sx,sy,sw,sh,dx,dy,dw,dh);
    out.innerHTML='<p class="muted">Working…</p>';
    (async function(){
      var lo=0.05,hi=0.95,best=await toBlob(c,hi);
      if(best.size>mx){var b=null;for(var i=0;i<8;i++){var q=(lo+hi)/2,t=await toBlob(c,q);if(t.size<=mx){b=t;lo=q}else hi=q}best=b||await toBlob(c,0.05)}
      var padded=false;if(best.size<mn){best=await pad(best,mn+200);padded=true}
      var url=URL.createObjectURL(best),kb=best.size/1024,ok=best.size<=mx&&best.size>=mn;
      out.innerHTML='<div class="rs-res"><img src="'+url+'" alt="Resized image preview" style="max-width:'+Math.min(w,320)+'px"><div><p><b>'+w+' × '+h+' px · '+fmt(kb,1)+' KB · JPG</b></p><p class="small '+(ok?'ok':'bad')+'">'+(ok?'Within the required size of '+(mn/1024)+'–'+(mx/1024)+' KB.':'Could not reach the size range; change the width and height and try again.')+'</p>'+(padded?'<p class="small muted">The compressed image was below the minimum size, so harmless padding was added to the file. The picture is unchanged.</p>':'')+'<a class="btn" href="'+url+'" download="'+esc(srcName)+'-'+w+'x'+h+'.jpg">Download JPG</a></div></div>';
    })();
  }
  run();
})();

/* ---------- 2. CGPA to percentage ---------- */
(function(){
  var box=$('[data-tool="cgpa"]');if(!box)return;
  var U=JSON.parse($('#cg-data').textContent),sel=$('#cg-uni'),cg=$('#cg-val'),res=$('#cg-res'),cm=$('#cg-m'),cs=$('#cg-s'),cust=$('#cg-custom');
  sel.innerHTML=U.map(function(u,i){return '<option value="'+i+'">'+esc(u.n)+'</option>'}).join('');
  function run(){
    var u=U[+sel.value],v=parseFloat(cg.value);cust.hidden=u.c!==true;
    var m=u.c?(+cm.value||10):u.m,s=u.c?(+cs.value||0):u.s,a=u.a||0;
    if(isNaN(v)||v<0||v>10){res.innerHTML='<p class="muted">Enter a CGPA between 0 and 10.</p>';return}
    var p=Math.min(100,Math.max(0,(v-s)*m+a));
    res.innerHTML='<p class="big">'+fmt(p,2)+'%</p><p class="small">Formula used: <b>'+esc(u.f||('('+'CGPA − '+s+') × '+m))+'</b></p>';
  }
  [sel,cg,cm,cs].forEach(function(x){x.addEventListener('input',run)});run();
  /* SGPA to CGPA */
  var rows=$('#sg-rows');function addRow(){var d=document.createElement('div');d.className='sg-row';d.innerHTML='<input type="number" step="0.01" min="0" max="10" placeholder="SGPA" aria-label="SGPA"><input type="number" step="0.5" min="0" placeholder="Credits" aria-label="Credits">';rows.appendChild(d);d.querySelectorAll('input').forEach(function(i){i.addEventListener('input',sg)})}
  function sg(){var t=0,c=0;rows.querySelectorAll('.sg-row').forEach(function(r){var a=r.querySelectorAll('input'),s=parseFloat(a[0].value),k=parseFloat(a[1].value);if(!isNaN(s)){k=isNaN(k)?1:k;t+=s*k;c+=k}});$('#sg-res').textContent=c?('CGPA = '+fmt(t/c,2)+' (credit-weighted average of '+rows.querySelectorAll('.sg-row').length+' semesters)'):'Enter the SGPA of each semester (and credits, if your university weights by credits).'}
  for(var i=0;i<4;i++)addRow();$('#sg-add').addEventListener('click',function(){addRow()});sg();
})();

/* ---------- 3. Negative marking score calculator ---------- */
(function(){
  var box=$('[data-tool="score"]');if(!box)return;
  var X=JSON.parse($('#sc-data').textContent),sel=$('#sc-exam'),body=$('#sc-body'),res=$('#sc-res');
  sel.innerHTML=X.map(function(x,i){return '<option value="'+i+'">'+esc(x.n)+'</option>'}).join('');
  function load(){var x=X[+sel.value];$('#sc-note').textContent=x.note||'';
    body.innerHTML=x.r.map(function(r,i){return '<tr><td><input class="sc-l" value="'+esc(r[0])+'" aria-label="Section"></td><td><input type="number" class="sc-q" value="'+r[1]+'" min="0" aria-label="Questions"></td><td><input type="number" class="sc-p" value="'+r[2]+'" step="0.01" aria-label="Marks for correct"></td><td><input type="number" class="sc-m" value="'+r[3]+'" step="0.01" aria-label="Marks deducted for wrong"></td><td><input type="number" class="sc-c" value="" min="0" aria-label="Correct answers" placeholder="0"></td><td><input type="number" class="sc-w" value="" min="0" aria-label="Wrong answers" placeholder="0"></td></tr>'}).join('');
    body.querySelectorAll('input').forEach(function(i){i.addEventListener('input',run)});run()}
  function run(){var tot=0,max=0,lost=0,att=0,cor=0,warn='',g=[];
    body.querySelectorAll('tr').forEach(function(tr){var v=function(c){return parseFloat(tr.querySelector(c).value)||0};var q=v('.sc-q'),p=v('.sc-p'),m=Math.abs(v('.sc-m')),c=v('.sc-c'),w=v('.sc-w');
      if(c+w>q)warn='Correct plus wrong answers cannot be more than the number of questions in a section.';
      tot+=c*p-w*m;max+=q*p;lost+=w*m;att+=c+w;cor+=c;g.push([tr.querySelector('.sc-l').value,p,m])});
    var acc=att?cor/att*100:0;
    res.innerHTML=(warn?'<p class="bad small">'+warn+'</p>':'')+'<div class="sc-grid"><div><small>Your score</small><b>'+fmt(tot,2)+'</b><span>out of '+fmt(max,2)+'</span></div><div><small>Marks lost to negative marking</small><b>'+fmt(lost,2)+'</b></div><div><small>Attempted</small><b>'+att+'</b></div><div><small>Accuracy</small><b>'+fmt(acc,1)+'%</b></div></div>'+
      '<p class="small" style="margin-top:10px"><b>Should you guess?</b> '+(function(){var seen={},d=g.filter(function(x){var k=x[1]+'/'+x[2];if(!x[1]||seen[k])return false;seen[k]=1;return true});g=d;return d})().map(function(x){var ev=(x[1]-3*x[2])/4,ev2=(x[1]-x[2])/2;return (g.length>1?esc(x[0])+': ':'')+'a blind guess among 4 options is worth '+fmt(ev,2)+' marks on average; after removing two wrong options it is worth '+fmt(ev2,2)+'.'}).join(' ')+'</p>';}
  sel.addEventListener('change',load);load();
})();

/* ---------- 4. JEE Main percentile and rank ---------- */
(function(){
  var box=$('[data-tool="jeerank"]');if(!box)return;
  var N=$('#jr-n'),P=$('#jr-p'),R=$('#jr-r');
  function fromP(){var n=+N.value,p=parseFloat(P.value);if(!n||isNaN(p)||p<0||p>100){$('#jr-pres').textContent='Enter a percentile between 0 and 100.';return}
    var r=Math.max(1,Math.round((100-p)*n/100)+1);$('#jr-pres').innerHTML='Estimated Common Rank List (CRL) rank: <b>about '+r.toLocaleString('en-IN')+'</b>. Roughly '+Math.round((100-p)*n/100).toLocaleString('en-IN')+' candidates are ahead of you.'}
  function fromR(){var n=+N.value,r=parseFloat(R.value);if(!n||!r||r<1||r>n){$('#jr-rres').textContent='Enter a rank between 1 and the number of candidates.';return}
    var p=100*(n-r)/n;$('#jr-rres').innerHTML='Percentile needed: <b>about '+fmt(p,4)+'</b>.'}
  [N,P].forEach(function(x){x.addEventListener('input',function(){fromP();fromR()})});R.addEventListener('input',fromR);fromP();fromR();
})();

/* ---------- 5. Typing speed test ---------- */
(function(){
  var box=$('[data-tool="typing"]');if(!box)return;
  var T=JSON.parse($('#ty-data').textContent),lang=$('#ty-lang'),dur=$('#ty-dur'),pas=$('#ty-pass'),txt=$('#ty-text'),inp=$('#ty-in'),clock=$('#ty-clock'),res=$('#ty-res');
  var t0=0,timer=null,done=false;
  function list(){var L=T[lang.value];pas.innerHTML=L.map(function(p,i){return '<option value="'+i+'">'+esc(p.t)+'</option>'}).join('');reset()}
  function reset(){clearInterval(timer);timer=null;t0=0;done=false;inp.value='';inp.disabled=false;txt.textContent=T[lang.value][+pas.value].p;txt.lang=lang.value==='hi'?'hi':'en';inp.lang=txt.lang;clock.textContent=fmtT(+dur.value*60);res.innerHTML=''}
  function fmtT(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
  function finish(){if(done)return;done=true;clearInterval(timer);inp.disabled=true;
    var mins=t0?Math.min((Date.now()-t0)/60000,+dur.value):+dur.value;mins=Math.max(mins,1/60);
    var typed=inp.value,keys=typed.length,tw=typed.trim().split(/\s+/).filter(Boolean),sw=T[lang.value][+pas.value].p.trim().split(/\s+/);
    var errs=0;for(var i=0;i<tw.length;i++){if(tw[i]!==sw[i])errs++}
    var gross=keys/5/mins,net=Math.max(0,gross-errs/mins),acc=tw.length?(tw.length-errs)/tw.length*100:0,kdph=keys/mins*60;
    var need=lang.value==='hi'?30:35;
    res.innerHTML='<div class="sc-grid"><div><small>Net speed</small><b>'+fmt(net,1)+' wpm</b><span>gross '+fmt(gross,1)+' wpm</span></div><div><small>Key depressions per hour</small><b>'+Math.round(kdph).toLocaleString('en-IN')+'</b><span>SSC data entry test needs 8,000</span></div><div><small>Word accuracy</small><b>'+fmt(acc,1)+'%</b><span>'+errs+' wrong of '+tw.length+' words</span></div><div><small>Time</small><b>'+fmtT(mins*60)+'</b><span>minutes:seconds</span></div></div><p class="small" style="margin-top:10px">'+(net>=need?'You meet the SSC typing-test speed of '+need+' wpm in '+(lang.value==='hi'?'Hindi':'English')+'.':'The SSC typing test for clerk posts needs '+need+' wpm in '+(lang.value==='hi'?'Hindi':'English')+'. Keep practising.')+'</p>'}
  inp.addEventListener('input',function(){if(done)return;if(!t0){t0=Date.now();timer=setInterval(function(){var left=+dur.value*60-(Date.now()-t0)/1000;clock.textContent=fmtT(left);if(left<=0)finish()},250)}});
  inp.addEventListener('paste',function(e){e.preventDefault()});
  $('#ty-finish').addEventListener('click',finish);$('#ty-reset').addEventListener('click',reset);
  lang.addEventListener('change',list);pas.addEventListener('change',reset);dur.addEventListener('change',reset);list();
})();
})();

/* in-hand salary calculator */
(function(){var box=document.querySelector('[data-tool="salary"]');if(!box)return;var D=JSON.parse(document.getElementById('sl-data').textContent),$=function(i){return document.getElementById(i)};
var lv=$('sl-lv');lv.innerHTML=D.levels.map(function(l){return '<option value="'+l[0]+'"'+(l[0]===6?' selected':'')+'>Level '+l[0]+' (₹'+l[1].toLocaleString('en-IN')+'): '+l[2]+'</option>'}).join('');
var r=function(x){return '₹'+Math.round(x).toLocaleString('en-IN')};
function run(){var L=D.levels.find(function(l){return l[0]===+lv.value}),y=Math.max(0,Math.min(35,+$('sl-y').value||0)),b=L[1];for(var i=0;i<y;i++)b=Math.round(b*1.03/100)*100;
var da=b*D.da/100,hra=b*(+$('sl-c').value)/100,big=$('sl-t').value==='1',lvl=L[0],ta=lvl<=2?(big?1350:900):lvl<=8?(big?3600:1800):(big?7200:3600),tada=ta*D.da/100,gross=b+da+hra+ta+tada,
nps=(b+da)*(+$('sl-n').value)/100,gis=lvl<=5?30:lvl<=9?60:120,net=gross-nps-gis;
$('sl-res').innerHTML='<div class="tw"><table><tbody><tr><td>Basic pay</td><td class="r num">'+r(b)+'</td></tr><tr><td>DA ('+D.da+'%)</td><td class="r num">'+r(da)+'</td></tr><tr><td>HRA</td><td class="r num">'+r(hra)+'</td></tr><tr><td>Transport allowance + DA on it</td><td class="r num">'+r(ta+tada)+'</td></tr><tr><th>Gross salary</th><th class="r num">'+r(gross)+'</th></tr><tr><td>Pension deduction (NPS/UPS)</td><td class="r num">− '+r(nps)+'</td></tr><tr><td>Group insurance (CGEGIS)</td><td class="r num">− '+r(gis)+'</td></tr><tr><th>In-hand per month (before income tax)</th><th class="r num">'+r(net)+'</th></tr></tbody></table></div><p class="small muted">About '+r(net*12)+' a year in hand, '+r(gross*12)+' gross. Estimate only; your pay slip may differ slightly.</p>'}
box.addEventListener('input',run);box.addEventListener('change',run);run()})();

/* marks percentage calculator */
(function(){var box=document.querySelector('[data-tool="pct"]');if(!box)return;var rows=document.getElementById('pc-rows'),$=function(i){return document.getElementById(i)};
function add(n){var d=document.createElement('div');d.className='tgrid pc-row';d.innerHTML='<label class="f">Subject or paper<input type="text" placeholder="e.g. Maths" value="'+(n||'')+'"></label><label class="f">Marks obtained<input type="number" min="0" step="0.01" inputmode="decimal"></label><label class="f">Maximum marks<input type="number" min="1" step="0.01" value="100" inputmode="decimal"></label>';rows.appendChild(d)}
function run(){var o=0,m=0,n=0;rows.querySelectorAll('.pc-row').forEach(function(r){var a=r.querySelectorAll('input'),x=parseFloat(a[1].value),y=parseFloat(a[2].value);if(!isNaN(x)&&y>0){o+=x;m+=y;n++}});
if(!m){$('pc-res').textContent='Enter the marks you got and the maximum marks.';$('pc-need').textContent='';return}var p=o/m*100;
$('pc-res').innerHTML='<b>'+p.toFixed(2)+'%</b> ('+o+' out of '+m+(n>1?' across '+n+' subjects':'')+')';var t=parseFloat($('pc-t').value);
if(!isNaN(t)){var need=Math.ceil(t/100*m*100)/100;$('pc-need').innerHTML=o>=need?'You are above '+t+'% by '+(o-need).toFixed(2).replace(/\.00$/,'')+' marks.':'You need <b>'+need+'</b> marks in total for '+t+'%: '+(need-o).toFixed(2).replace(/\.00$/,'')+' more than now.'}}
add('Paper 1');$('pc-add').addEventListener('click',function(){add('');run()});box.addEventListener('input',run);run()})();

/* exam score calculator */
(function(){var box=document.querySelector('[data-tool="cutscore"]');if(!box)return;var X=JSON.parse(document.getElementById('xs-data').textContent),$=function(i){return document.getElementById(i)},sel=$('xs-ex');
var f=function(v){return (Math.round(v*100)/100).toString()};
sel.innerHTML=X.map(function(x,i){return '<option value="'+i+'"'+(x.code==='NTPC'?' selected':'')+'>'+x.title+'</option>'}).join('');
var cat=0;
function draw(){var x=X[+sel.value];$('xs-pat').textContent=x.secs.reduce(function(a,s){return a+s.q},0)+' questions, '+f(x.max)+' marks. '+Array.from(new Set(x.secs.map(function(s){return '+'+f(s.m)+' per correct, −'+f(s.w)+' per wrong'}))).join('; ')+'.';
$('xs-rows').innerHTML='<div class="tw"><table><thead><tr><th>Section</th><th>Correct</th><th>Wrong</th></tr></thead><tbody>'+x.secs.map(function(s,i){return '<tr><td>'+s.n+' <span class="small muted">('+s.q+' Q)</span></td><td><input type="number" min="0" max="'+s.q+'" data-c="'+i+'" inputmode="numeric" style="width:5.5em"></td><td><input type="number" min="0" max="'+s.q+'" data-w="'+i+'" inputmode="numeric" style="width:5.5em"></td></tr>'}).join('')+'</tbody></table></div>'
 +(x.cut?'<label class="f" style="margin-top:10px">Your category (for the cut-off check)<select id="xs-cat">'+x.cut.rows.map(function(r,i){return '<option value="'+i+'">'+r[0]+'</option>'}).join('')+'</select></label>':'');run()}
function run(){var x=X[+sel.value],tot=0,c=0,w=0,bad='';x.secs.forEach(function(s,i){var a=Math.max(0,+(box.querySelector('[data-c="'+i+'"]').value||0)),b=Math.max(0,+(box.querySelector('[data-w="'+i+'"]').value||0));if(a+b>s.q)bad=s.n;c+=a;w+=b;tot+=a*s.m-b*s.w});
if(bad){$('xs-res').innerHTML='<p style="color:var(--bad)">In '+bad+', correct + wrong is more than the number of questions.</p>';return}
var acc=c+w?Math.round(c/(c+w)*100):0,h='<p style="font-size:1.4rem;margin:0"><b>Your score: '+f(tot)+' / '+f(x.max)+'</b></p><p class="small">Attempted '+(c+w)+' · correct '+c+' · wrong '+w+' · accuracy '+acc+'% · marks lost to negative marking: '+f(x.secs.reduce(function(a,s,i){return a+(+(box.querySelector('[data-w="'+i+'"]').value||0))*s.w},0))+'</p>';
if(x.cut){var cs=$('xs-cat'),r=x.cut.rows[cs?+cs.value:0],cv=parseFloat(r[1]);h+='<div class="panel" style="margin-top:10px"><p class="small muted" style="margin:0">'+x.cut.t+'</p><p style="margin:6px 0 0">Last cut-off for <b>'+r[0]+'</b>: <b>'+r[1]+'</b></p>'+(x.cut.same&&!isNaN(cv)?(tot>=cv?'<p style="color:var(--good);margin:6px 0 0"><b>You are '+f(tot-cv)+' marks above the last cut-off.</b></p>':'<p style="color:var(--bad);margin:6px 0 0"><b>You are '+f(cv-tot)+' marks below the last cut-off.</b></p>'):'<p class="small muted" style="margin:6px 0 0">That cut-off is for a different stage or total, so compare with care.</p>')+'</div>'}
$('xs-res').innerHTML=h+(window.a2zShare?window.a2zShare('I worked out my '+x.title+' score on A2Z Prep: '+f(tot)+'/'+f(x.max)+'. Check yours: https://www.a2zprep.in/tools/score-calculator/','Share with friends who wrote the exam:'):'')}
sel.addEventListener('change',draw);box.addEventListener('input',function(e){if(e.target!==sel)run()});box.addEventListener('change',function(e){if(e.target.id==='xs-cat')run()});draw()})();

/* tiny JPEG-only PDF writer used by image-to-PDF and PDF compressor */
window.A2ZPDF=function(pages){/* pages: [{jpg:Uint8Array,w,h,pw,ph}] -> Blob */
  var enc=new TextEncoder(),parts=[],off=0,xref=[],put=function(x){var b=typeof x==='string'?enc.encode(x):x;parts.push(b);off+=b.length};
  var obj=function(n,body,stream){xref[n]=off;put(n+' 0 obj\n'+body+(stream?'\nstream\n':'\nendobj\n'));if(stream){put(stream);put('\nendstream\nendobj\n')}};
  put('%PDF-1.4\n%âã\n');var n=pages.length,kids=[];for(var i=0;i<n;i++)kids.push((3+i*3)+' 0 R');
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');obj(2,'<< /Type /Pages /Kids ['+kids.join(' ')+'] /Count '+n+' >>');
  pages.forEach(function(p,i){var b=3+i*3,pw=p.pw,ph=p.ph,s=Math.min(pw/p.w,ph/p.h),dw=p.w*s,dh=p.h*s,x=(pw-dw)/2,y=(ph-dh)/2,cs='q '+dw.toFixed(2)+' 0 0 '+dh.toFixed(2)+' '+x.toFixed(2)+' '+y.toFixed(2)+' cm /Im0 Do Q';
    obj(b,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+pw.toFixed(2)+' '+ph.toFixed(2)+'] /Resources << /XObject << /Im0 '+(b+1)+' 0 R >> >> /Contents '+(b+2)+' 0 R >>');
    obj(b+1,'<< /Type /XObject /Subtype /Image /Width '+p.w+' /Height '+p.h+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+p.jpg.length+' >>',p.jpg);
    obj(b+2,'<< /Length '+cs.length+' >>',enc.encode(cs))});
  var last=3+n*3,xo=off,t='xref\n0 '+last+'\n0000000000 65535 f \n';for(var j=1;j<last;j++)t+=String(xref[j]).padStart(10,'0')+' 00000 n \n';
  put(t+'trailer\n<< /Size '+last+' /Root 1 0 R >>\nstartxref\n'+xo+'\n%%EOF\n');return new Blob(parts,{type:'application/pdf'})};
function a2zJpg(canvas,q){return new Promise(function(r){canvas.toBlob(function(b){b.arrayBuffer().then(function(a){r(new Uint8Array(a))})},'image/jpeg',q)})}
function a2zKB(n){return (n/1024).toFixed(1)+' KB'}
function a2zDl(blob,name,res,extra){var u=URL.createObjectURL(blob);res.innerHTML='<p><b>Ready: '+a2zKB(blob.size)+'</b>'+(extra||'')+'</p><a class="btn" download="'+name+'" href="'+u+'">Download '+name+'</a>'}

/* image to PDF */
(function(){var box=document.querySelector('[data-tool="img2pdf"]');if(!box)return;var $=function(i){return document.getElementById(i)},files=[];
$('ip-f').addEventListener('change',function(){files=[].slice.call(this.files);$('ip-go').disabled=!files.length;$('ip-res').textContent=files.length?files.length+' image(s) chosen.':''});
function load(f){return new Promise(function(r,j){var im=new Image();im.onload=function(){r(im)};im.onerror=j;im.src=URL.createObjectURL(f)})}
$('ip-go').addEventListener('click',async function(){var res=$('ip-res');res.textContent='Working…';try{var ims=[];for(var f of files)ims.push(await load(f));var max=+$('ip-max').value*1024||0,a4=$('ip-page').value==='a4',q=.85,sc=1,blob;
 for(var t=0;t<12;t++){var pages=[];for(var im of ims){var lim=1800*sc,k=Math.min(1,lim/Math.max(im.naturalWidth,im.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*k);c.height=Math.round(im.naturalHeight*k);var g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(im,0,0,c.width,c.height);
   pages.push({jpg:await a2zJpg(c,q),w:c.width,h:c.height,pw:a4?595.28:c.width*0.75,ph:a4?841.89:c.height*0.75})}
  blob=A2ZPDF(pages);if(!max||blob.size<=max)break;if(q>.45)q-=.1;else sc*=.8}
 a2zDl(blob,'documents.pdf',res,' · '+ims.length+' page(s)'+(max&&blob.size>max?' · could not get under the limit; try fewer pages':''))}catch(e){res.textContent='Could not read one of the images. Use JPG or PNG files.'}})})();

/* compress PDF */
(function(){var box=document.querySelector('[data-tool="pdfz"]');if(!box)return;var $=function(i){return document.getElementById(i)},file=null;
$('pz-f').addEventListener('change',function(){file=this.files[0]||null;$('pz-go').disabled=!file;$('pz-res').textContent=file?'Original size: '+a2zKB(file.size):''});
$('pz-go').addEventListener('click',async function(){var res=$('pz-res');if(!window.pdfjsLib){res.textContent='The PDF reader is still loading. Try again in a moment (you need to be online the first time).';return}
 res.textContent='Reading the PDF…';try{pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';var doc=await pdfjsLib.getDocument({data:await file.arrayBuffer()}).promise,max=+$('pz-max').value*1024||0,sc=+$('pz-dpi').value,q=.75,blob,canv=[];
 for(var i=1;i<=doc.numPages;i++){var pg=await doc.getPage(i),vp=pg.getViewport({scale:sc}),c=document.createElement('canvas');c.width=Math.round(vp.width);c.height=Math.round(vp.height);var g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);await pg.render({canvasContext:g,viewport:vp}).promise;canv.push({c:c,pw:vp.width/sc,ph:vp.height/sc});res.textContent='Rendering page '+i+' of '+doc.numPages+'…'}
 for(var t=0;t<14;t++){var pages=[];for(var x of canv){var c2=x.c;if(t>5){var f=Math.pow(.85,t-5);c2=document.createElement('canvas');c2.width=Math.max(200,Math.round(x.c.width*f));c2.height=Math.round(x.c.height*c2.width/x.c.width);c2.getContext('2d').drawImage(x.c,0,0,c2.width,c2.height)}
   pages.push({jpg:await a2zJpg(c2,q),w:c2.width,h:c2.height,pw:x.pw,ph:x.ph})}blob=A2ZPDF(pages);if(!max||blob.size<=max)break;if(q>.35)q-=.08}
 a2zDl(blob,file.name.replace(/\.pdf$/i,'')+'-compressed.pdf',res,' (was '+a2zKB(file.size)+')'+(max&&blob.size>max?' · this is the smallest it could go; try "Normal" sharpness':''))}catch(e){res.textContent='Could not read this PDF. It may be password-protected or damaged.'}})})();

/* document checker */
(function(){var box=document.querySelector('[data-tool="doccheck"]');if(!box)return;var $=function(i){return document.getElementById(i)},P=JSON.parse($('dc-presets').textContent),sel=$('dc-p');
sel.innerHTML=P.map(function(p,i){return '<option value="'+i+'">'+p.n+'</option>'}).join('')+'<option value="pdf">PDF document (enter the limit below the result)</option>';
function show(rows,fix){$('dc-res').innerHTML='<div class="tw"><table><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+(r[2]?'✅':'❌')+'</td></tr>'}).join('')+'</tbody></table></div>'+(rows.every(function(r){return r[2]})?'<p style="color:var(--good)"><b>Looks good to upload.</b></p>':'<p style="color:var(--bad)"><b>Fix the ❌ items before uploading.</b> '+fix+'</p>')}
function run(){var f=$('dc-f').files[0];if(!f){$('dc-res').textContent='';return}var kb=f.size/1024;
 if(sel.value==='pdf'){var ok=/pdf$/i.test(f.type)||/\.pdf$/i.test(f.name);show([['File type',f.type||f.name.split('.').pop(),ok],['Size',kb.toFixed(1)+' KB (most forms allow 100–300 KB)',kb<=300]],'<a href="/tools/compress-pdf/">Compress the PDF</a> or <a href="/tools/image-to-pdf/">make one from images</a>.');return}
 var p=P[+sel.value],im=new Image();im.onload=function(){var w=im.naturalWidth,h=im.naturalHeight,jpg=/jpe?g$/i.test(f.type),dimOk=Math.abs(w-p.w)/p.w<.12&&Math.abs(h-p.h)/p.h<.12;
  show([['File type',(f.type||'unknown')+' (JPG needed)',jpg],['Size',kb.toFixed(1)+' KB (allowed '+p.min+'–'+p.max+' KB)',kb>=p.min&&kb<=p.max],['Pixels',w+' × '+h+' (expected about '+p.w+' × '+p.h+')',dimOk]],'<a href="/tools/photo-signature-resizer/">Fix it with the photo and signature resizer</a>.')+'';if(p.note)$('dc-res').insertAdjacentHTML('beforeend','<p class="small muted">'+p.note+'</p>')};
 im.onerror=function(){show([['File type',f.type||'unknown',false]],'Use a JPG image.')};im.src=URL.createObjectURL(f)}
$('dc-f').addEventListener('change',run);sel.addEventListener('change',run)})();
