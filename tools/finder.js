/* A2Z Prep career and exam finder: matches a student's studies, age, category, state and interests to exam rules in #xf-data. */
(function(){
  var el=document.getElementById('xf-data');if(!el)return;var stp={};try{stp=JSON.parse(el.getAttribute('data-stp')||'{}')}catch(e){}
  var D=JSON.parse(el.textContent),$=function(s){return document.querySelector(s)},$$=function(s){return Array.prototype.slice.call(document.querySelectorAll(s))};
  var RANK={'5':0,'10':1,'12':2,grad:3,pg:4},QN={'5':'Class 5','10':'Class 10','12':'Class 12',grad:'a degree',pg:'a master\'s degree'};
  var CN={},MY='a2z-myexams';
  $$('#xf-form input[name=c]').forEach(function(x){CN[x.value]=x.parentNode.textContent.trim()});
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var mine=function(){try{return JSON.parse(localStorage.getItem(MY))||[]}catch(e){return []}};
  var fmt=function(n){return (Math.round(n*10)/10).toString().replace(/\.0$/,'')};
  var vals=function(n){return $$('#xf-form input[name='+n+']:checked').map(function(x){return x.value})};

  function age(){
    var dob=$('#xf-dob').value,on=$('#xf-on').value;
    if(dob){var b=new Date(dob),o=on?new Date(on):new Date();if(isNaN(b))return null;
      var y=o.getFullYear()-b.getFullYear(),m=o.getMonth()-b.getMonth(),d=o.getDate()-b.getDate();if(d<0){m--;d+=new Date(o.getFullYear(),o.getMonth(),0).getDate()}if(m<0){y--;m+=12}
      $('#xf-exact').innerHTML='Your age'+(on?' on '+o.toLocaleDateString('en-IN',{day:'numeric',month:'long',year:'numeric'}):' today')+': <b>'+y+' years, '+m+' months, '+d+' days</b>. Each exam counts age on its own cut-off date.';
      return (o-b)/31557600000}
    $('#xf-exact').textContent='';
    var a=parseFloat($('#xf-age').value);return isNaN(a)?null:a;
  }

  var MON=['january','february','march','april','may','june','july','august','september','october','november','december'];
  /* the exam's age cut-off date rolled forward to its next cycle: '1 August 2026' -> 1 August 2027 once that date has passed */
  function nextOn(s){
    var m=/^(\d{1,2}) ([A-Za-z]+) (\d{4})$/.exec(s||'');if(!m)return null;var mi=MON.indexOf(m[2].toLowerCase());if(mi<0)return null;
    var y=+m[3],t=new Date();t.setHours(0,0,0,0);var d=new Date(y,mi,+m[1]);while(d<t){y++;d=new Date(y,mi,+m[1])}
    return {d:d,later:y>+m[3]};
  }
  function check(r,u){
    var why=[],warn=[],up=RANK[u.q],need=RANK[r.q];
    var ua=u.age,onTxt=r.on,no=(!u.aon&&ua!==null)?nextOn(r.on):null;
    if(no){ua=u.dob?(no.d-new Date(u.dob))/31557600000:u.age+(no.d-new Date())/31557600000;
      if(no.later)onTxt=no.d.toLocaleDateString('en-IN',{day:'numeric',month:'long',year:'numeric'})+' for the next exam (last time: '+r.on+')'}
    if(up<need){
      if(u.fy&&up+1===need){if(r.fy)warn.push('You can apply in your final year, if you have the result by the date in the notice.');else why.push('Needs '+QN[r.q]+' with the result out before you apply')}
      else why.push('Needs '+QN[r.q]);
    }
    if(r.qx!==undefined&&up>RANK[r.qx])why.push(r.qw||'Only for school students');
    if(r.req.length&&!r.req.some(function(c){return u.c.indexOf(c)>=0}))why.push('Needs '+r.req.map(function(c){return c==='bankjob'?'a job in a bank':CN[c]||c}).join(' or '));
    var other=r.st&&u.st&&r.st!==u.st,rel=0,lim='';
    if(r.dom&&other)why.push(r.dom);
    if(u.cat!=='gen'){var v=r.rel[u.cat];if(v===null){if(u.cat==='pwd')why.push('Not open to persons with disabilities')}else if(!other)rel=v||0}
    if(ua!==null){
      if(r.min&&ua<r.min&&u.age<r.min)why.push('Minimum age is '+fmt(r.min));
      else if(r.max!==null&&ua>=r.max+rel+1)why.push('Upper age limit is '+fmt(r.max+rel)+(rel?' with your relaxation':'')+(no&&no.later&&u.age<r.max+rel+1?', and you will be over it by the next exam\'s cut-off date':''));
      else if(r.max!==null&&ua>=r.max+rel+(u.dob?0.5:0))warn.push('You are close to the upper age limit. Check your date of birth against the cut-off date in the new notice.');
    }
    if(r.max!==null&&r.job)lim='Age '+(r.min?fmt(r.min):'no minimum')+'–'+fmt(r.max)+(rel?' (up to '+fmt(r.max+rel)+' for you)':'')+(onTxt?', counted on '+onTxt:'');
    else if(r.job&&r.max===null)lim='No upper age limit';
    if(other)warn.push(r.open?'Open to every Indian citizen, but reserved seats and age relaxation are only for '+r.st+' residents.':'A '+r.st+' exam: check the domicile and language rules in the notice.');
    if(u.cat!=='gen'&&r.job&&!other&&r.rel[u.cat]===0&&r.max!==null)warn.push('No category relaxation in the upper age for this exam.');
    return {r:r,ok:!why.length,why:why,warn:warn,lim:lim,fit:r.t.some(function(t){return u.i.indexOf(t)>=0}),other:other};
  }

  /* application window: o = first day, c = last day, x = what is next, r = date only reported. Compared with today, so 'Apply by' goes away by itself */
  function win(a){
    var t=new Date(),iso=t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2),x=a&&a.x||'',rep=a&&a.r?' (as reported)':'';
    var f=function(s,y){var p=s.split('-');return +p[2]+' '+MON[p[1]-1].charAt(0).toUpperCase()+MON[p[1]-1].slice(1,3)+(y?' '+p[0]:'')};
    if(a&&a.c&&a.c>=iso){var more=(/^(with|for) /.test(x)?' '+x:'')+rep;
      return a.o&&a.o>iso?{c:'soon',s:1,t:'Apply '+f(a.o,a.o.slice(0,4)!==a.c.slice(0,4))+' to '+f(a.c,1),x:more?('Dates '+more.trim()).replace('Dates (as reported)','Dates as reported'):''}:{c:'open',s:0,t:'Apply by '+f(a.c,1),x:more.trim().replace(/^with/,'With').replace('(as reported)','').trim()+(rep?(more.trim()===rep.trim()?'':' ')+'(last date as reported)':'')}}
    return {c:'shut',s:2,t:'Applications not open now',x:/^(with|for) /.test(x)?'Next notice not out yet':x}}

  function badge(r){
    if(r.ok===true)return '<a class="xb ok" href="'+esc(r.src[1])+'" target="_blank" rel="noopener">✓ Checked with '+esc(r.src[0])+'</a>';
    if(r.ok==='part')return '<a class="xb pt" href="'+esc(r.src[1])+'" target="_blank" rel="noopener">Partly checked with '+esc(r.src[0])+'</a>';
    if(r.ok==='bulletin')return '<a class="xb pt" href="'+esc(r.src[1])+'" target="_blank" rel="noopener">Check the information bulletin on '+esc(r.src[0])+'</a>';
    return '<span class="xb no">Not yet confirmed from the official notice</span>';
  }

  function card(x,my){
    var r=x.r,key=r.k+'|'+r.n,on=my.indexOf(key)>=0,w=win(r.ap);
    return '<div class="fcard xc'+(x.ok?'':' no')+'"><div class="top"><b>'+esc(r.n)+'</b><span class="st '+(x.ok?'y':'n')+'">'+(x.ok?'You’re eligible':'Not yet')+'</span></div>'
      +(x.ok?'<p class="xwin"><span class="xap '+w.c+'">'+esc(w.t)+'</span>'+(w.x?' <span class="small">'+esc(w.x)+'</span>':'')+'</p>':'')
      +(x.ok?'':'<p class="xwhy">'+esc(x.why.join('. '))+'.</p>')
      +(r.fw?'<p>'+esc(r.fw)+'</p>':'')
      +(x.lim||r.pay&&r.pay!=='As per post'?'<p class="small">'+[x.lim?esc(x.lim):'',r.pay&&r.pay!=='As per post'?'Starting pay <b>'+esc(r.pay)+'</b>':''].filter(Boolean).join(' · ')+'</p>':'')
      +'<p class="small">'+esc(r.note)+'</p>'
      +x.warn.map(function(w){return '<p class="small xw">'+esc(w)+'</p>'}).join('')
      +(r.nx?'<p class="small"><b>Dates:</b> '+esc(r.nx)+'</p>':'')
      +'<p class="small">'+badge(r)+'</p>'
      +'<p class="plinks"><a href="'+r.u+'">Exam guide →</a><a href="'+r.p+'">Practice</a>'+(r.m?'<a href="'+r.m+'">Mock test</a>':'')+(r.b?'<a href="'+r.b+'">Notes</a>':'')
      +(x.ok?'<button type="button" class="xadd'+(on?' on':'')+'" data-k="'+esc(key)+'">'+(on?'✓ In my exams':'+ Add to my exams')+'</button>':'')+'</p></div>';
  }

  function group(t,sub,xs,my){
    return xs.length?'<h2 class="xh">'+t+' <span class="muted small">'+xs.length+'</span></h2>'+(sub?'<p class="small muted">'+sub+'</p>':'')+'<div class="fres">'+xs.map(function(x){return card(x,my)}).join('')+'</div>':'';
  }

  function run(){
    var u={q:$('#xf-qual').value,fy:$('#xf-fy').checked,c:vals('c'),i:vals('i'),cat:$('#xf-cat').value,st:$('#xf-st').value,age:age(),dob:$('#xf-dob').value,aon:$('#xf-on').value};
    save(u);
    if(!u.q){$('#xf-out').innerHTML='<p class="fsum">Choose your highest qualification to see the exams you’re eligible for.</p>';return}
    var my=mine(),res=D.map(function(r){return check(r,u)}),jobs=res.filter(function(x){return x.r.job}),study=res.filter(function(x){return !x.r.job});
    var okj=jobs.filter(function(x){return x.ok}),oks=study.filter(function(x){return x.ok}),no=res.filter(function(x){return !x.ok});
    var byfit=function(a,b){return (b.fit-a.fit)||(a.ok&&b.ok?win(a.r.ap).s-win(b.r.ap).s:0)||((a.r.ok===true?0:1)-(b.r.ok===true?0:1))};
    var home=okj.filter(function(x){return u.st&&x.r.st===u.st}),away=okj.filter(function(x){return x.r.st&&x.r.st!==u.st}),nat=okj.filter(function(x){return !x.r.st});
    var top=u.i.length?nat.filter(function(x){return x.fit}):[],rest=u.i.length?nat.filter(function(x){return !x.fit}):nat;
    var sum=okj.length?'You’re eligible for '+okj.length+' government job exam'+(okj.length>1?'s':'')+(oks.length?' and '+oks.length+' entrance or course exam'+(oks.length>1?'s':''):'')+'.':(oks.length?'No government job exams fit yet, but you’re eligible for '+oks.length+' entrance or course exam'+(oks.length>1?'s':'')+'.':'None of these fit yet. The reasons are below.');
    var nop=okj.concat(oks).filter(function(x){return win(x.r.ap).c==='open'}).length;if(okj.length+oks.length)sum+=' '+(nop?nop+' of them '+(nop>1?'are':'is')+' taking applications now.':'None of them is taking applications today, so check each card for what comes next.');
    if(u.age===null)sum+=' Add your age or date of birth to check age limits.';
    $('#xf-out').innerHTML='<p class="fsum">'+sum+'</p><p class="small"><a href="#" id="xf-share">Copy a link to these results</a> <span id="xf-shmsg" class="muted"></span> · <a href="/my-prep/">My preparation dashboard →</a></p>'
      +group('Matches your interests','',top.sort(byfit),my)
      +group(u.i.length?'Other central government exams you’re eligible for':'Central government exams you’re eligible for','',rest.sort(byfit),my)
      +group('Your state: '+esc(u.st||''),stp[u.st]?'<a href="'+stp[u.st]+'">All '+esc(u.st)+' exams, next dates and free notes</a>':'',home.sort(byfit),my)
      +group(u.st?'Other states\' exams':'State government exams','Choose your state above to sort these. Reserved seats and relaxation are usually only for that state\'s residents.',away.sort(byfit),my)
      +group('Further study: entrance and course exams','Admission to college, a master\'s or school, and professional courses. Age limits apply only where shown.',oks.sort(byfit),my)
      +(no.length?'<details class="xno"><summary>Not yet open to you ('+no.length+') and why</summary><div class="fres">'+no.sort(byfit).map(function(x){return card(x,my)}).join('')+'</div></details>':'');
  }

  function save(u){
    var p=new URLSearchParams();if(u.q)p.set('q',u.q);if(u.fy)p.set('fy','1');if(u.c.length)p.set('c',u.c.join('.'));if(u.i.length)p.set('i',u.i.join('.'));
    if(u.cat!=='gen')p.set('cat',u.cat);if(u.st)p.set('st',u.st);if($('#xf-dob').value)p.set('dob',$('#xf-dob').value);else if($('#xf-age').value)p.set('age',$('#xf-age').value);
    try{history.replaceState(null,'',location.pathname+(p.toString()?'?'+p:''));localStorage.setItem('a2z-finder',p.toString())}catch(e){}
  }

  function load(){
    var sp=new URLSearchParams(location.search);
    if(!location.search){try{var s=localStorage.getItem('a2z-finder');if(s)sp=new URLSearchParams(s)}catch(e){}}
    var q=sp.get('q');if(q==='10'||q==='12'||q==='grad'||q==='pg'||q==='5')$('#xf-qual').value=q;
    if(sp.get('fy'))$('#xf-fy').checked=true;
    (sp.get('c')||'').split('.').concat((sp.get('i')||'').split('.')).forEach(function(v){if(/^[a-z]+$/.test(v))$$('#xf-form input[value='+v+']').forEach(function(x){x.checked=true})});
    if((sp.get('c')||'')!=='')$('.xmore').open=true;
    var c=sp.get('cat');if(c&&/^(obc|sc|pwd)$/.test(c))$('#xf-cat').value=c;
    var st=sp.get('st');if(st&&$$('#xf-st option').some(function(o){return o.value===st}))$('#xf-st').value=st;
    var d=sp.get('dob');if(d&&/^\d{4}-\d{2}-\d{2}$/.test(d))$('#xf-dob').value=d;else{var a=sp.get('age');if(a&&/^\d{1,2}(\.\d+)?$/.test(a))$('#xf-age').value=a}
  }

  $('#xf-form').addEventListener('input',run);$('#xf-form').addEventListener('change',run);
  $('#xf-form').addEventListener('submit',function(e){e.preventDefault()});
  $('#xf-age').addEventListener('input',function(){$('#xf-dob').value=''});
  $('#xf-out').addEventListener('click',function(e){
    var b=e.target.closest('.xadd');
    if(b){var k=b.getAttribute('data-k'),m=mine(),i=m.indexOf(k);if(i>=0)m.splice(i,1);else m.push(k);try{localStorage.setItem(MY,JSON.stringify(m))}catch(er){}
      b.classList.toggle('on',i<0);b.textContent=i<0?'✓ In my exams':'+ Add to my exams';return}
    if(e.target.id==='xf-share'){e.preventDefault();var t=location.href;
      (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){$('#xf-shmsg').textContent='Link copied.'},function(){$('#xf-shmsg').textContent=t})}
  });
  load();run();
})();
