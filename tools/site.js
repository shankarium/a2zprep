/* A2Z Prep — small progressive enhancements. Pages work fully without this file. */
(function(){
  var $=function(s,r){return (r||document).querySelector(s)};
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};

  /* Old single-page links (#exam-CGL, #practice, #syllabus) -> new pages */
  var OLD={CGL:'ssc-cgl',CHSL:'ssc-chsl',MTS:'ssc-mts',GD:'ssc-gd',NTPC:'rrb-ntpc',GRPD:'rrb-group-d',IBPSCL:'ibps-clerk',IBPSPO:'ibps-po'};
  var h=location.hash.slice(1);
  if(h.indexOf('exam-')===0&&OLD[h.slice(5)]){location.replace('/'+OLD[h.slice(5)]+'/');return}
  if(h==='practice'){location.replace('/practice/');return}
  if(h==='syllabus'){location.replace('/syllabus/');return}

  /* Practice: tap an option to check it; the solution opens */
  var store={get:function(){try{return JSON.parse(localStorage.getItem('a2z-ans')||'{}')}catch(e){return {}}},
             set:function(v){try{localStorage.setItem('a2z-ans',JSON.stringify(v))}catch(e){}}};
  var qs=$$('.q[data-a]');
  if(qs.length){
    var ans=store.get(),T={on:false};
    var score=$('#score');
    var shareRes=function(att,cor,lastQ){
      /* share your practice score: shown after 5 answers, under the score bar or after the questions */
      if(att<5||!window.a2zShare)return;
      var t=(document.querySelector('h1')||{}).textContent||document.title;t=t.replace(/\s+/g,' ').trim();
      var txt=(cor/att>=.5?'I got '+cor+'/'+att+' right in "'+t+'" on A2Z Prep. Can you beat me?':'I am practising "'+t+'" on A2Z Prep. Join me!')+' Free practice: '+location.origin+location.pathname;
      var box=document.getElementById('res-share');
      if(!box){box=document.createElement('div');box.id='res-share';box.className='res-share';
        if(score){score.insertAdjacentElement('afterend',box)}else{var last=qs[qs.length-1];(last&&last.parentNode?last.parentNode:document.querySelector('main')||document.body).appendChild(box)}}
      if(lastQ&&att%5===0)lastQ.insertAdjacentElement('afterend',box);
      box.innerHTML=window.a2zShare(txt,'Share your score and challenge a friend.','practice-score');
      if(att>=10)box.insertAdjacentHTML('beforeend','<p class="small" style="margin-top:8px"><a href="/my-report/">📊 See your strengths and weaknesses report →</a></p>');
    };
    var upd=function(lastQ){
      var ids=qs.map(function(q){return q.id}),att=0,cor=0;
      ids.forEach(function(id){if(ans[id]){att++;if(ans[id].ok)cor++}});
      if(score){score.classList.toggle('on',att>0);$('#sc-att').textContent=att+' / '+ids.length;$('#sc-cor').textContent=cor;
      $('#sc-acc').textContent=att?Math.round(cor/att*100)+'%':'–';}
      shareRes(att,cor,lastQ);
    };
    var mark=function(q,pick,save){
      var a=+q.getAttribute('data-a');
      $$('.opt',q).forEach(function(b,i){b.disabled=true;if(i===a)b.classList.add('right');else if(i===pick)b.classList.add('wrong')});
      var r=$('.ans',q);if(r&&pick!==a&&pick>=0)r.insertAdjacentHTML('afterbegin','Not quite. ');
      if(r&&pick===a)r.classList.add('ok');
      var d=$('details.sol',q);if(d)d.open=true;
      if(save){ans[q.id]={pick:pick<0?pick:orig(q,pick),ok:pick===a,d:Date.now()};store.set(ans)}
      upd(save?q:null);
    };
    /* Daily refresh: the order of questions within each topic, and of options where order does not matter,
       changes every day (India date) and is the same for everyone that day. Saved answers keep the original option index. */
    var orig=function(q,i){var b=$$('.opt',q)[i];return b?+b.getAttribute('data-o'):i};
    var posOf=function(q,o){var bs=$$('.opt',q);for(var i=0;i<bs.length;i++)if(+bs[i].getAttribute('data-o')===o)return i;return o};
    var ds=+new Date(Date.now()+330*60000).toISOString().slice(0,10).replace(/-/g,'');
    var rnd=function(){ds|=0;ds=ds+0x6D2B79F5|0;var t=Math.imul(ds^ds>>>15,1|ds);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
    var shuf=function(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a};
    qs.forEach(function(q){$$('.opt',q).forEach(function(b,i){b.setAttribute('data-o',i)})});
    var tops=$$('h3.ptopic'),par=[];tops.forEach(function(h){if(par.indexOf(h.parentNode)<0)par.push(h.parentNode)});
    par.forEach(function(pn){var hs=tops.filter(function(h){return h.parentNode===pn}),last=hs[hs.length-1].nextElementSibling,end=last?last.nextSibling:null;
      var pairs=hs.map(function(h){return [h,h.nextElementSibling]});shuf(pairs).forEach(function(pr){pn.insertBefore(pr[0],end);if(pr[1])pn.insertBefore(pr[1],end)})});
    $$('.stack').forEach(function(st){var k=[].slice.call(st.children);if(k.length>1&&k.every(function(c){return c.matches('article.q,.setwrap')}))shuf(k).forEach(function(c){st.appendChild(c)})});
    qs.forEach(function(q){
      if(!q.hasAttribute('data-mix'))return;
      var ol=$('.opts',q),a=+q.getAttribute('data-a');
      shuf([].slice.call(ol.children)).forEach(function(li,k){ol.appendChild(li);var kk=$('.k',li);if(kk)kk.textContent='ABCDE'[k];if(+$('.opt',li).getAttribute('data-o')===a)q.setAttribute('data-a',k)});
      var r=$('.ans',q);if(r)r.textContent=r.textContent.replace(/^Answer: [A-E]\./,'Answer: '+'ABCDE'[+q.getAttribute('data-a')]+'.');
    });
    var secs=$$('.psec');(secs.length?secs:[document]).forEach(function(sx){$$('.qno',sx).forEach(function(n,k){n.textContent='Q'+(k+1)+'.'})});
    qs=$$('article.q[data-a]');
    if(location.hash){var tg=document.getElementById(location.hash.slice(1));if(tg)setTimeout(function(){tg.scrollIntoView()},0)}
    qs.forEach(function(q){
      $$('.opt',q).forEach(function(b,i){b.addEventListener('click',function(){if(T.on){T.sel(q,i);return}if(!b.disabled)mark(q,i,true)})});
      if(ans[q.id])mark(q,ans[q.id].pick<0?-1:posOf(q,ans[q.id].pick),false);
    });
    var reset=$('#sc-reset');
    if(reset)reset.addEventListener('click',function(){qs.forEach(function(q){delete ans[q.id]});store.set(ans);location.reload()});
    upd();

    /* Timed mode: n unattempted questions from the chosen section, solutions hidden until submit */
    var tm=$('#timed');
    if(tm){
      var fmt=function(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)};
      var vis=function(el){return !el.closest('.psec')||!el.closest('.psec').hidden};
      T.sel=function(q,i){$$('.opt',q).forEach(function(b,j){b.classList.toggle('sel',j===i)});T.picks[q.id]=i;
        var c=$('#tm-done');if(c)c.textContent=Object.keys(T.picks).length};
      var finish=function(auto){
        if(!T.on)return;T.on=false;clearInterval(T.iv);document.body.classList.remove('timing');
        var cor=0,wr=0,used=Math.min(T.secs,(Date.now()-T.t0)/1000);
        T.set.forEach(function(q){$$('.opt',q).forEach(function(b){b.classList.remove('sel')});
          if(q.id in T.picks){var p=T.picks[q.id];if(p===+q.getAttribute('data-a'))cor++;else wr++;mark(q,p,true)}else mark(q,-1,false)});
        var n=T.set.length,sk=n-cor-wr;
        tm.className='timed res';
        tm.innerHTML='<div><b>'+(auto?'Time up. ':'')+'You scored '+cor+' / '+n+'</b><span class="small">'+cor+' correct, '+wr+' wrong, '+sk+' not answered · time used '+fmt(used)+' of '+fmt(T.secs)+'. Every solution is open below.</span></div>'
          +'<div class="timed-c"><button class="btn" type="button" id="tm-again">Another timed test</button></div>';
        $('#tm-again').addEventListener('click',function(){location.reload()});
        var sc=$('#score');if(sc)sc.hidden=false;
        tm.scrollIntoView({block:'start'});
      };
      $('#tm-go').addEventListener('click',function(){
        var n=+$('#tm-n').value,todo=qs.filter(function(q){return vis(q)&&!ans[q.id]});
        if(!todo.length){tm.querySelector('.small').textContent='You have answered every question here. Press Reset at the bottom to clear your answers, or pick another section.';return}
        T.set=todo.slice(0,n);T.picks={};T.on=true;document.body.classList.add('timing');
        qs.forEach(function(q){q.hidden=T.set.indexOf(q)<0});
        $$('.ptopic').forEach(function(h){var st=h.nextElementSibling;h.hidden=!st||!$$('.q',st).some(function(q){return !q.hidden})});
        $$('.psec').forEach(function(sx){sx.hidden=!$$('.q',sx).some(function(q){return !q.hidden})});
        var pk=$('.psecs');if(pk)pk.hidden=true;var sc=$('#score');if(sc)sc.hidden=true;
        T.secs=Math.ceil(T.set.length*0.75)*60;T.t0=Date.now();
        tm.className='timed run';
        tm.innerHTML='<div><span class="tm-clock" id="tm-clock" aria-live="off">'+fmt(T.secs)+'</span><span class="small"><b id="tm-done">0</b> of '+T.set.length+' answered · change any answer until you submit</span></div>'
          +'<div class="timed-c"><button class="btn" type="button" id="tm-end">Submit</button></div>';
        $('#tm-end').addEventListener('click',function(){finish(false)});
        T.iv=setInterval(function(){var left=T.secs-(Date.now()-T.t0)/1000,c=$('#tm-clock');c.textContent=fmt(left);c.classList.toggle('low',left<60);if(left<=0)finish(true)},500);
        tm.scrollIntoView({block:'start'});
      });
    }
  }

  /* Eligibility finder */
  var fd=$('#find-data');
  if(fd){
    var D=JSON.parse(fd.textContent),RANK={'10':1,'12':2,grad:3},QL={'10':'10th pass','12':'12th pass',grad:'graduate'};
    var run=function(){
      var qual=$('#f-qual').value,rel=+$('#f-cat').value,dob=$('#f-dob').value,on=$('#f-on').value;
      if(dob){var b=new Date(dob),o=on?new Date(on):new Date();var y=o.getFullYear()-b.getFullYear(),m=o.getMonth()-b.getMonth(),d=o.getDate()-b.getDate();if(d<0){m--;d+=new Date(o.getFullYear(),o.getMonth(),0).getDate()}if(m<0){y--;m+=12}
        $('#f-age').value=((o-b)/31557600000).toFixed(2);$('#f-exact').innerHTML='Exact age'+(on?' on '+o.toLocaleDateString('en-IN',{day:'numeric',month:'long',year:'numeric'}):' today')+': <b>'+y+' years, '+m+' months, '+d+' days</b>.'}
      else $('#f-exact').textContent='';
      var age=+$('#f-age').value,NOREL={AGNI:1,NAVY:1,IAF:1,NDA:1,CDS:1};
      var rows=D.map(function(r){
        var rl=NOREL[r.code]?0:rel,ok=true,why=r.nomax?'No upper age limit':'Age limit '+r.min+'–'+(r.max+rl)+(rel&&NOREL[r.code]?' (no category relaxation)':'');
        if(RANK[qual]<RANK[r.q]){ok=false;why='Needs '+QL[r.q]}
        else if(age<r.min){ok=false;why='Minimum age '+r.min}
        else if(age>r.max+rl){ok=false}
        return {r:r,ok:ok,why:why};
      }).sort(function(a,b){return b.ok-a.ok});
      var n=rows.filter(function(x){return x.ok}).length;
      $('#f-sum').textContent=n?('You can apply for '+n+' of '+D.length+' exam routes as a '+QL[qual]+' aged '+age+'.'):'None of these fit yet. The reasons are shown below; more open up after your next qualification.';
      $('#f-res').innerHTML=rows.map(function(x){var r=x.r;return '<div class="fcard'+(x.ok?'':' no')+'"><div class="top"><b>'+r.label+'</b><span class="st '+(x.ok?'y':'n')+'">'+(x.ok?'You can apply':'Not eligible')+'</span></div><p>'+r.desc+'</p><p class="small">Starting pay <b>'+r.pay+'</b> · '+x.why+'</p><p class="plinks"><a href="'+r.url+'">Exam guide →</a>'+(r.mock?'<a href="'+r.mock+'">📝 Free mock test</a>':'')+(r.book?'<a href="'+r.book+'">📖 Study material</a>':'')+'</p></div>'}).join('');
    };
    ['#f-qual','#f-age','#f-cat','#f-dob','#f-on'].forEach(function(s){$(s).addEventListener('input',run)});$('#f-age').addEventListener('input',function(){$('#f-dob').value=''});
    var sp=new URLSearchParams(location.search),p=sp.get('q'),pd=sp.get('dob'),pc=sp.get('cat');
    if(p&&RANK[p]){$('#f-qual').value=p;if(p!=='grad')$('#f-age').value=p==='10'?18:19}
    if(pc&&$('#f-cat option[value="'+pc.replace(/[^0-9]/g,'')+'"]'))$('#f-cat').value=pc;
    if(pd&&/^\d{4}-\d{2}-\d{2}$/.test(pd)){$('#f-dob').value=pd;setTimeout(function(){$('#f-sum').scrollIntoView({block:'start'})},50)}
    $('#finder-form').addEventListener('submit',function(e){e.preventDefault()});
    run();
  }
})();
/* category tabs */
(function(){
  document.querySelectorAll('[data-tabs]').forEach(function(box){
    var tabs=box.querySelectorAll('.ctab'),panes=box.querySelectorAll('.cpane');
    box.classList.add('tabs-on');
    function show(i){tabs.forEach(function(t,j){t.setAttribute('aria-selected',i===j?'true':'false');t.tabIndex=i===j?0:-1});panes.forEach(function(p,j){p.classList.toggle('on',i===j)})}
    tabs.forEach(function(t,i){t.addEventListener('click',function(){show(i)});t.addEventListener('keydown',function(ev){var k=ev.key==='ArrowRight'?1:ev.key==='ArrowLeft'?-1:0;if(k){var n=(i+k+tabs.length)%tabs.length;show(n);tabs[n].focus()}})});
    show(0);
  });
})();

/* Site search: loads /assets/search.json on first use and filters as you type */
(function(){
  var forms=[].slice.call(document.querySelectorAll('form[data-search]'));
  if(!forms.length)return;
  var idx=null,loading=null;
  function load(){if(idx)return Promise.resolve(idx);if(loading)return loading;
    loading=fetch('/assets/search.json').then(function(r){return r.json()}).then(function(d){idx=d.map(function(x){x._t=x.t.toLowerCase();x._k=x.k.toLowerCase();x._n=x.n?'|'+x.n.toLowerCase()+'|':'';x._s=(x.t+' '+x.a+' '+x.d+' '+x.k+' '+(x.n||'')).toLowerCase();return x});return idx}).catch(function(){idx=[];return idx});return loading}
  var RANK={'Exam guide':0,'Syllabus & pattern':1,'Admit card & result':2,'Practice':3,'Study material':2,'Page':4};
  /* words that carry no meaning in a search, and Hindi words with their English ones */
  var FILL=' a an the i am me my to for of in on is are do does did can could should will want need how what which who when where after before with without and or best good easy easiest top get become exam exams test tests take give please tell about be it want prepare preparation study pass passed ';
  var HI={'नौकरी':'job','नौकरियां':'job','सरकारी':'govt','बैंक':'bank','रेलवे':'railway','शिक्षक':'teaching','टीचर':'teaching','पुलिस':'police','सेना':'defence','आर्मी':'defence','गणित':'maths','विज्ञान':'science','रीजनिंग':'reasoning','अंग्रेजी':'english','सिलेबस':'syllabus','पाठ्यक्रम':'syllabus','पात्रता':'eligibility','रिजल्ट':'result','परिणाम':'result','एडमिट':'admit','कार्ड':'card','प्रवेश':'admit','करंट':'current','अफेयर्स':'affairs','एसएससी':'ssc','यूपीएससी':'upsc','नीट':'neet','जेईई':'jee','सीटेट':'ctet','पीएससी':'psc','डॉक्टर':'neet','इंजीनियर':'jee','मॉक':'mock','नोट्स':'notes','कक्षा':'class','परीक्षा':'','परीक्षाएं':'','तैयारी':''};
  function find(q){q=q.toLowerCase().trim();if(!q)return[];
    var raw=q.replace(/[?!.,"'’]/g,' ').replace(/\s+/g,' ').trim(),out=[],seen={};
    /* "Start here" rows answer a question typed in full, such as "what to do after 12th" (tools/search_help.py) */
    idx.forEach(function(x){if(!x.h)return;if(!x._h)x._h=x.h.map(function(p){return new RegExp(p)});var b=-1;x._h.forEach(function(r,i){if(b<0&&r.test(raw))b=i});if(b>=0)out.push([200-(x.o||0),x])});
    q=raw.split(' ').map(function(w){return HI[w]!==undefined?HI[w]:w}).join(' ').replace(/[^a-z0-9 +]/g,' ').trim();
    var all=q?q.split(/\s+/):[],ws=all.filter(function(w){return FILL.indexOf(' '+w+' ')<0});if(!ws.length)ws=out.length?[]:all;var name=ws.join(' ');
    function pass(min){idx.forEach(function(x){if(x.h||seen[x.u])return;var sc=0,hit=0;for(var i=0;i<ws.length;i++){var w=ws[i];if(x._s.indexOf(w)<0)continue;hit++;if(x._t.indexOf(w)>=0)sc+=3;if((' '+x._t).indexOf(' '+w)>=0)sc+=2;if(w.length>2&&x._k.indexOf(w)>=0)sc+=4}
      if(!hit||hit<min)return;if(x._n&&(x._n.indexOf('|'+q+'|')>=0||x._n.indexOf('|'+name+'|')>=0))sc+=30;seen[x.u]=1;out.push([sc-(RANK[x.k]||0)*0.5-(ws.length-hit)*20,x])})}
    if(ws.length){pass(ws.length);if(!out.length&&ws.length>1)pass(Math.ceil(ws.length/2))}
    out.sort(function(a,b){return b[0]-a[0]});var u={};return out.map(function(o){return o[1]}).filter(function(x){if(u[x.u])return false;u[x.u]=1;return true})}
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  forms.forEach(function(f){
    var inp=f.querySelector('input'),ul=f.querySelector('.sres'),full=f.hasAttribute('data-full'),sel=-1,res=[];
    function close(){if(full)return;ul.hidden=true;inp.setAttribute('aria-expanded','false');sel=-1}
    function draw(){var q=inp.value;res=find(q).slice(0,full?40:8);sel=-1;
      if(!q.trim()){ul.innerHTML='';close();return}
      ul.innerHTML=res.length?res.map(function(x,i){return '<li role="option" id="'+ul.id+'-'+i+'"><a href="'+x.u+'"><b>'+esc(x.t)+'</b><span>'+esc(x.k)+'</span></a></li>'}).join('')+(full?'':'<li class="sall"><a href="/search/?q='+encodeURIComponent(q)+'">See all results</a></li>')
        :'<li class="snone">No match for that. <a href="/my-report/#skill-check"><b>Not sure what to prepare for? Help me choose</b></a> or try an exam name, such as "CGL" or "NEET". Not on A2Z Prep yet? <a href="/request/#need='+encodeURIComponent(q)+'">Ask us to add it</a></li>';
      ul.hidden=false;inp.setAttribute('aria-expanded','true')}
    function hi(){[].slice.call(ul.querySelectorAll('li[role=option]')).forEach(function(li,i){li.classList.toggle('on',i===sel);if(i===sel)inp.setAttribute('aria-activedescendant',li.id)})}
    inp.addEventListener('focus',function(){load().then(function(){if(inp.value)draw()})});
    inp.addEventListener('input',function(){load().then(draw)});
    inp.addEventListener('keydown',function(e){
      if(e.key==='ArrowDown'){e.preventDefault();sel=Math.min(sel+1,res.length-1);hi()}
      else if(e.key==='ArrowUp'){e.preventDefault();sel=Math.max(sel-1,0);hi()}
      else if(e.key==='Enter'){if(sel>=0&&res[sel]){e.preventDefault();location.href=res[sel].u}else if(res[0]&&!full){e.preventDefault();location.href=res[0].u}else if(full)e.preventDefault()}
      else if(e.key==='Escape'){close();inp.blur()}});
    document.addEventListener('click',function(e){if(!f.contains(e.target))close()});
    if(full){var q=new URLSearchParams(location.search).get('q');if(q){inp.value=q;load().then(draw)}inp.focus()}
  });
})();

/* Home: "What are you looking for?" chooser */
(function(){
  var box=document.querySelector('[data-chooser]');if(!box)return;
  var data=JSON.parse(document.getElementById('chooser-data').textContent);
  var LV={'10':1,'12':2,'grad':3,'pg':4,'any':9},q='any',g='all';
  var out=document.getElementById('cres'),sum=document.getElementById('cres-sum');
  var QN={'any':'','10':'after 10th','12':'after 12th','grad':'for graduates','pg':'for postgraduates'};
  var GN={'all':'','job':'government job','bank':'bank job','defence':'defence and police','teach':'teaching and research','college':'college admission','pg':"master's and PG"};
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function draw(){
    var r=data.filter(function(x){return LV[x.q]<=LV[q]&&(g==='all'||x.g.indexOf(g)>=0)});
    if(q!=='any')r.sort(function(a,b){return (LV[b.q]===LV[q])-(LV[a.q]===LV[q])});
    out.innerHTML=r.map(function(x){return '<a class="ccard" href="'+x.u+'"><span class="cs">'+esc(x.s)+'</span><b>'+esc(x.n)+'</b><span class="cd">'+esc(x.d)+'</span>'+(x.x?'<span class="cx">Next: '+esc(x.x)+'</span>':'')+'</a>'}).join('')||'<p class="muted">No exam on A2Z Prep matches this combination yet. Try another goal.</p>';
    var t=[GN[g],QN[q]].filter(Boolean).join(' ');
    sum.textContent=r.length+' exam'+(r.length===1?'':'s')+(t?' · '+t:' on A2Z Prep');
  }
  [].slice.call(box.querySelectorAll('.pick')).forEach(function(b){b.addEventListener('click',function(){
    var k=b.hasAttribute('data-q')?'q':'g';
    [].slice.call(box.querySelectorAll('.pick[data-'+k+']')).forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false')});
    if(k==='q')q=b.getAttribute('data-q');else g=b.getAttribute('data-g');draw()})});
  draw();
})();

/* Exam practice page: filter by section */
(function(){
  var g=document.querySelector('.psecs');if(!g)return;
  var bs=[].slice.call(g.querySelectorAll('.pick')),ss=[].slice.call(document.querySelectorAll('.psec'));
  bs.forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-sec');
    bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false')});
    ss.forEach(function(s){s.hidden=!(v==='all'||s.getAttribute('data-sec')===v)})})});
})();

/* Online study material: reading inside an exam's notes (?b=book) */
(function(){
  var r=document.querySelector('.reader[data-books]');
  if(r){
    var rt=r.querySelector('.rtoc details'); if(rt&&window.innerWidth<900) rt.removeAttribute('open');
    var b=(location.hash.match(/^#b=([\w-]+)/)||[])[1]||new URLSearchParams(location.search).get('b'),d={};
    try{d=JSON.parse(r.getAttribute('data-books'))}catch(e){}
    var x=b&&d[b];
    if(x){
      var esc=function(s){var t=document.createElement('span');t.textContent=s;return t.innerHTML};
      var bar=r.querySelector('.bookbar');bar.hidden=false;
      bar.innerHTML='Reading the <a href="/study-material/'+b+'/">'+esc(x[0])+' study material</a> · topic '+x[5]+' of '+x[6];
      var h=x[1]?'<a class="pv" href="'+x[1]+'#b='+b+'"><span>Previous</span>'+esc(x[2])+'</a>':'<a class="pv" href="/study-material/'+b+'/"><span>Back to</span>Contents</a>';
      h+=x[3]?'<a class="nx" href="'+x[3]+'#b='+b+'"><span>Next</span>'+esc(x[4])+'</a>':'<a class="nx" href="/study-material/'+b+'/"><span>Finished</span>Back to contents</a>';
      r.querySelector('.pn').innerHTML=h;
      r.querySelectorAll('.rtoc ol a').forEach(function(a){var u=a.getAttribute('href');if(u.indexOf('#')<0)a.setAttribute('href',u+'#b='+b)});
      try{localStorage.setItem('a2z-last-'+b,location.pathname)}catch(e){}
    }
  }
  var s=document.querySelector('[data-start]');
  if(s){var bk=s.getAttribute('data-start'),p=null;try{p=localStorage.getItem('a2z-last-'+bk)}catch(e){}
    if(p){var a=document.createElement('a');a.className='btn';a.href=p+'#b='+bk;a.textContent='Continue where you left off';s.parentNode.insertBefore(a,s);s.className='btn ghost'}}
})();

/* Daily quiz: 10 questions a day, same for everyone (India date), streak kept in this browser */
(function(){
  var box=document.getElementById('dq'),hd=document.getElementById('hd-streak');
  if(!box&&!hd)return;
  var KEY='a2z-daily';
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){return {}}}
  function save(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch(e){}}
  function day(off){var d=new Date(Date.now()+330*60000+(off||0)*86400000);return d.toISOString().slice(0,10)}
  var today=day(0),yest=day(-1),st=load();st.hist=st.hist||{};
  function streak(){return st.last===today||st.last===yest?(st.streak||0):0}
  if(hd){var c=streak();
    if(st.hist[today]!=null){hd.textContent='Done today: '+st.hist[today]+'/10 · streak '+c+(c===1?' day':' days');var b=document.getElementById('hd-btn');if(b)b.textContent="See today's result"}
    else if(c)hd.textContent='Your streak: '+c+(c===1?' day':' days')+'. Keep it going today.'}
  if(!box)return;
  function esc(s){var t=document.createElement('span');t.textContent=s;return t.innerHTML.replace(/&lt;(\/?)u&gt;/g,'<$1u>')}
  function nice(d){return new Date(d+'T00:00:00Z').toLocaleDateString('en-IN',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})}
  function fm(s){return esc(s).replace(/&lt;(\/?(?:br|table|tr|td|th|b|i|u|sup|sub))&gt;/g,'<$1>').replace(/([^\s^])\^(?:\(((?:[^()]|\([^()]*\))*)\)|([−-]?(?:\d+|Δ?[A-Za-zα-ω∞])))/g, function (m, p, a, b) { return p + '<sup>' + (a || b) + '</sup>'; })}
  var src=box.getAttribute('data-src');
  /* the pool is split into small files (/assets/daily/): fetch the index, pick today's 10, fetch only their files */
  fetch(src+'index.json').then(function(r){return r.json()}).then(function(I){
    var seed=+today.replace(/-/g,'');
    function rnd(){seed|=0;seed=seed+0x6D2B79F5|0;var t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296}
    var pk=[];[['ga',3],['qa',3],['rs',2],['en',2]].forEach(function(p){var b=[];for(var x=0;x<(I.n[p[0]]||0);x++)b.push(x);for(var j=0;j<p[1]&&b.length;j++)pk.push([p[0],b.splice(Math.floor(rnd()*b.length),1)[0]])});
    var F={};pk.forEach(function(p){F[p[0]+'-'+Math.floor(p[1]/I.c)]=1});
    return Promise.all(Object.keys(F).map(function(f){return fetch(src+f+'.json').then(function(r){return r.json()}).then(function(L){F[f]=L})})).then(function(){
    var rows=pk.map(function(p){return F[p[0]+'-'+Math.floor(p[1]/I.c)][p[1]%I.c]}),pick=rows.map(function(r,i){return i});
    var cur=st.day&&st.day.d===today?st.day:{d:today,p:{}};st.day=cur;
    var L='ABCDE',N=pick.length;
    box.innerHTML='<div class="dq-top"><span>'+nice(today)+'</span><span>Answered <b id="dq-n">0</b> / '+N+'</span><span>Streak <b id="dq-s">'+streak()+'</b></span></div><div class="stack" id="dq-list"></div><div id="dq-res"></div>';
    var list=document.getElementById('dq-list');
    pick.forEach(function(ix,n){var r=rows[ix];
      var art=document.createElement('article');art.className='q';art.innerHTML='<p class="qtext"><span class="qno">Q'+(n+1)+'.</span>'+fm(r[1])+'</p><ol class="opts">'
        +r[2].map(function(o,i){return '<li><button class="opt" type="button"><span class="k">'+L[i]+'</span>'+fm(o)+'</button></li>'}).join('')+'</ol>'
        +'<details class="sol"><summary>Show answer and solution</summary><p class="ans">Answer: '+L[r[3]]+'. '+fm(r[2][r[3]])+'</p><div class="blk s"><h4>Solution</h4><p>'+fm(r[4])+'</p></div><p class="dq-src muted">From the <a href="'+r[6]+'">'+esc(r[5])+' practice questions</a></p></details>';
      list.appendChild(art);
      var bs=[].slice.call(art.querySelectorAll('.opt'));
      function show(p){bs.forEach(function(b,i){b.disabled=true;if(i===r[3])b.classList.add('right');else if(i===p)b.classList.add('wrong')});art.querySelector('details').open=true}
      bs.forEach(function(b,i){b.addEventListener('click',function(){if(b.disabled)return;cur.p[n]=i;show(i);save(st);count()})});
      if(cur.p[n]!=null)show(cur.p[n]);
    });
    function count(){
      var done=Object.keys(cur.p).length;document.getElementById('dq-n').textContent=done;
      if(done<N)return;
      var sc=0,grid='';pick.forEach(function(ix,n){var ok=cur.p[n]===rows[ix][3];if(ok)sc++;grid+=ok?'🟩':'🟥'});
      if(st.hist[today]==null){st.streak=st.last===yest?(st.streak||0)+1:1;st.best=Math.max(st.best||0,st.streak);st.last=today;st.hist[today]=sc;try{document.dispatchEvent(new CustomEvent('a2z:act',{detail:{kind:'daily',score:sc,of:N,date:today}}))}catch(e){}
        var ks=Object.keys(st.hist).sort();while(ks.length>90)delete st.hist[ks.shift()];save(st)}
      var s=st.streak,txt='A2Z Prep daily quiz, '+nice(today)+': I scored '+st.hist[today]+'/10\n'+grid+'\nStreak: '+s+(s===1?' day':' days')+'\nTry today\'s quiz: https://www.a2zprep.in/daily-quiz/';
      document.getElementById('dq-s').textContent=s;
      var res=document.getElementById('dq-res');
      res.innerHTML='<div class="dq-res"><h2>You scored '+st.hist[today]+' / 10</h2><p class="dq-grid" aria-hidden="true">'+grid+'</p><p>Streak: <b>'+s+(s===1?' day':' days')+'</b> · best '+st.best+'. A new quiz starts at midnight (India time).</p>'
        +(window.a2zShare?window.a2zShare(txt,'Challenge your friends with today\'s quiz.','daily-quiz'):'')+'</div>';
    }
    count();
  })}).catch(function(){box.innerHTML='<p>Could not load today\'s quiz. Check your connection and refresh the page.</p>'});
})();

/* Request page: builds a message and opens an Instagram DM (Instagram cannot pre-fill text, so we copy it first) */
(function(){
  var f=document.getElementById('rq');if(!f)return;
  var sp=new URLSearchParams(location.search);if(!sp.get('need')&&!sp.get('from')&&location.hash.length>1)sp=new URLSearchParams(location.hash.slice(1));var need=sp.get('need'),from=sp.get('from');
  if(need)f.querySelector('#rq-other').value=need.slice(0,80);
  if(from&&/^\/[\w\-\/]*$/.test(from))f.querySelector('#rq-page').value='https://www.a2zprep.in'+from;
  var msg=function(){
    var ex=f.querySelector('#rq-exam').value,ot=f.querySelector('#rq-other').value.trim(),pg=f.querySelector('#rq-page').value.trim(),nt=f.querySelector('#rq-note').value.trim();
    var wants=[].slice.call(f.querySelectorAll('input[name=w]:checked')).map(function(c){return c.value});
    var t='Hi A2Z Prep! Request:';
    if(ex||ot)t+='\nExam: '+(ex||'')+(ex&&ot?' / ':'')+ot;
    if(wants.length)t+='\nNeed: '+wants.join(', ');
    if(pg)t+='\nPage: '+pg;
    if(nt)t+='\nNote: '+nt;
    return t};
  var out=f.querySelector('#rq-msg'),st=f.querySelector('#rq-st');
  var upd=function(){out.value=msg()};f.addEventListener('input',upd);f.addEventListener('change',upd);upd();
  f.addEventListener('submit',function(ev){ev.preventDefault();var t=msg();
    var go=function(ok){st.textContent=ok?'Message copied. In Instagram, paste it into the chat and send.':'Copy the message above, then paste it into the Instagram chat.';
      window.open('https://ig.me/m/a2zprep.in','_blank','noopener')};
    try{navigator.clipboard.writeText(t).then(function(){go(true)},function(){out.select();go(false)})}catch(e){out.select();go(false)}});
})();

/* State filter on hub pages: All India (everything), National only, or one state's exams first and then national exams (choice kept in this browser) */
(function(){
  var bars=[].slice.call(document.querySelectorAll('.stbar'));if(!bars.length)return;
  var M;try{M=JSON.parse(bars[0].getAttribute('data-map'))}catch(e){return}
  var KEY='a2z-state',cur='national',saved=null,locNote='';try{saved=localStorage.getItem(KEY)}catch(e){}
  if(saved!==null)cur=saved==='all'?'':saved;
  var main=document.getElementById('main')||document.body,busy=false;
  function stOf(h){for(var s in M.pre)for(var i=0;i<M.pre[s].length;i++)if(h.indexOf(M.pre[s][i])===0)return s;return ''}
  function seg(h){var m=/^\/([^\/?#]+)\//.exec(h);return m?m[1]:''}
  function isNat(h){if(M.ex.indexOf(seg(h))>=0)return true;for(var i=0;i<(M.nat||[]).length;i++)if(h.indexOf(M.nat[i])===0)return true;return false}
  /* 'st' = belongs to a state, 'nat' = national exam, '' = not an exam link */
  function kind(h){var s=stOf(h);if(s)return s;return isNat(h)?'nat':''}
  /* 'here' = the chosen state has at least one exam on this page; if not, national exams are shown instead of an empty page */
  var here=true;
  function onPage(s){return [].some.call(main.querySelectorAll('a[href^="/"]'),function(a){return !a.closest('.stbar')&&stOf(a.getAttribute('href'))===s})}
  function hides(k){if(!k||!cur)return false;if(cur==='national')return k!=='nat';if(!(M.n[cur]||0)||!here)return k!=='nat';return k!=='nat'&&k!==cur}
  /* The chosen state's exams are moved into a block at the top of the page, with national exams after them.
     Each moved item leaves a hidden placeholder, so every change of the filter first puts things back where they were. */
  var moved=[],box=null;
  function restore(){for(var i=moved.length-1;i>=0;i--){var m=moved[i];if(m.ph.parentNode){m.ph.parentNode.insertBefore(m.el,m.ph);m.ph.parentNode.removeChild(m.ph)}}
    moved=[];if(box&&box.parentNode)box.parentNode.removeChild(box);box=null}
  function stop(el){return !el||el===main||el===document.body||/^(SECTION|MAIN|BODY)$/.test(el.tagName)||el.classList.contains('wrap')||!!el.querySelector('.stbar')}
  function exLinks(el){var ls=[].slice.call(el.querySelectorAll('a[href^="/"]'));if(el.matches('a[href^="/"]'))ls.unshift(el);return ls.filter(function(a){return !a.closest('.stbar')&&!a.closest('[data-sthide]')&&kind(a.getAttribute('href'))})}
  function mine(el){var ls=exLinks(el);return ls.length&&ls.every(function(a){return kind(a.getAttribute('href'))===cur})}
  function lift(){
    var picked=[];
    [].forEach.call(main.querySelectorAll('a[href^="/"]'),function(a){
      if(a.closest('.stbar')||a.closest('[data-sthide]')||kind(a.getAttribute('href'))!==cur)return;
      var u=a.closest('li,article,.card,.mk-card,tr')||a;if(!main.contains(u)||!mine(u))return;
      while(!stop(u.parentNode)&&mine(u.parentNode))u=u.parentNode;
      picked.push(u)});
    picked=picked.filter(function(u,i){return picked.indexOf(u)===i&&!picked.some(function(v){return v!==u&&v.contains(u)})});
    if(!picked.length)return;
    /* the block goes just before the first exam list below the filter, without leaving the filter's page band */
    var bar=main.querySelector('.stwrap')||main.querySelector('.stbar'),c=bar,x=null,host=null;
    while(c&&c.parentNode){var p=c.parentNode;
      for(var s=c.nextElementSibling;s;s=s.nextElementSibling)if(s.tagName!=='SCRIPT'&&[].some.call(s.querySelectorAll('a[href^="/"]'),function(a){return kind(a.getAttribute('href'))})){x=s;break}
      if(x||p===main||p.classList.contains('wrap')){host=p;break}c=p}
    if(x&&x.previousElementSibling&&/^H[23]$/.test(x.previousElementSibling.tagName))x=x.previousElementSibling;
    box=document.createElement('div');box.className='stmine';
    var h=document.createElement('h2');h.className='sthead';h.textContent=cur+' exams';box.appendChild(h);
    if(x)x.parentNode.insertBefore(box,x);else if(host)host.appendChild(box);else bar.parentNode.insertBefore(box,bar.nextSibling);
    var shells={};
    picked.forEach(function(u){
      var chain=[],p=u.parentNode;while(!stop(p)){chain.unshift(p);p=p.parentNode}
      var key=chain.map(function(e){return e.tagName+'.'+e.className}).join('>'),inner=shells[key];
      if(!inner){inner=box;chain.forEach(function(e){var k=e.cloneNode(false);['id','data-sthide','data-fhide','style'].forEach(function(a){k.removeAttribute(a)});
        if(e.tagName==='TABLE'){var th=[].filter.call(e.children,function(t){return t.tagName==='THEAD'})[0];if(th)k.appendChild(th.cloneNode(true))}
        inner.appendChild(k);inner=k});shells[key]=inner}
      var ph=document.createElement('template');ph.setAttribute('data-sthide','1');
      u.parentNode.insertBefore(ph,u);inner.appendChild(u);moved.push({el:u,ph:ph})});
  }
  function esc(s){var t=document.createElement('span');t.textContent=s;return t.innerHTML}
  function apply(){
    busy=true;restore();
    here=!cur||cur==='national'||onPage(cur);
    [].forEach.call(main.querySelectorAll('[data-sthide]'),function(el){el.removeAttribute('data-sthide')});
    if(cur){
      [].forEach.call(main.querySelectorAll('a[href^="/"]'),function(a){
        if(a.closest('.stbar'))return;var h=a.getAttribute('href');if(!hides(kind(h)))return;
        var u=a.closest('li,article,.card,.mk-card,tr')||a;
        if(u!==a&&[].some.call(u.querySelectorAll('a[href^="/"]'),function(b){var k=kind(b.getAttribute('href'));return k&&!hides(k)}))u=a;
        u.setAttribute('data-sthide','1')});
      if(cur!=='national'&&here&&(M.n[cur]||0))lift();
      [].forEach.call(main.querySelectorAll('h2,h3'),function(h){var n=h.nextElementSibling;
        if(n&&n.children.length&&[].every.call(n.children,function(c){return c.hasAttribute('data-sthide')}))h.setAttribute('data-sthide','1');
        /* a heading whose whole list was moved up into the state's block */
        else if(n&&n.tagName==='TEMPLATE'){for(;n&&!/^H[23]$/.test(n.tagName);n=n.nextElementSibling)if(!n.hasAttribute('data-sthide'))return;h.setAttribute('data-sthide','1')}});
      /* a panel or section whose exam links are all hidden would otherwise leave its heading and "Next:" line behind: hide the whole block */
      [].forEach.call(main.querySelectorAll('.panel,section,article'),function(b){
        if(b.hasAttribute('data-sthide')||b.querySelector('.stbar'))return;
        var ls=b.querySelectorAll('a[href^="/"]'),ex=0;
        for(var i=0;i<ls.length;i++){if(!ls[i].closest('[data-sthide]'))return;if(kind(ls[i].getAttribute('href')))ex++}
        if(ex||b.querySelector('template[data-sthide]'))b.setAttribute('data-sthide','1')});
    }
    var natOn=box&&exLinks(main).some(function(a){return !box.contains(a)&&kind(a.getAttribute('href'))==='nat'});
    if(natOn){var nh=document.createElement('h2');nh.className='sthead stnat';nh.textContent='National exams';box.appendChild(nh)}
    var n=cur&&cur!=='national'?(M.n[cur]||0):0,html,pre=locNote&&locNote===cur?'Your location: <b>'+esc(cur)+'</b>. ':'',clr=' <button type="button" class="stclr">Show all India</button>';
    if(!cur)html='Showing national exams and every state\'s exams.';
    else if(cur==='national')html='Showing national exams only. For state exams like Kerala PSC, TNPSC or BPSC, choose your state, or All India, from the list.';
    else if(n&&here)html='Showing '+esc(cur)+(box&&!natOn?' exams.':' exams first, then national exams.')+clr;
    else if(n)html='There are no '+esc(cur)+' exams on this page yet, so national exams are shown.'+clr;
    else html='We do not cover any '+esc(cur)+' exams yet, so national exams are shown. <a href="/request/#need='+encodeURIComponent(cur+' state exams')+'">Ask us to add them</a>.'+clr;
    bars.forEach(function(b){b.querySelector('select').value=cur;var m=b.querySelector('.stmsg');m.innerHTML=pre+html;
      var c=m.querySelector('.stclr');if(c)c.addEventListener('click',function(){set('')})});
    setTimeout(function(){busy=false;try{document.dispatchEvent(new Event('a2z-state'))}catch(e){}},0);
  }
  function set(v){cur=v;try{localStorage.setItem(KEY,v===''?'all':v)}catch(e){}apply()}
  bars.forEach(function(b){b.querySelector('select').addEventListener('change',function(){set(this.value)})});
  /* Use my location: the position is matched to a state inside this page using a built-in boundary map; it is never sent anywhere */
  var G=null;
  function inside(x,y,r){var c=false,n=r.length/2,j=n-1;for(var i=0;i<n;i++){var xi=r[2*i],yi=r[2*i+1],xj=r[2*j],yj=r[2*j+1];
    if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c;j=i}return c}
  function locate(lat,lon){var nm,b=null,bd=1e9;
    for(nm in G)if(G[nm].some(function(r){return inside(lon,lat,r)}))return nm==='Jammu and Kashmir'&&lon>=75.95?'Ladakh':nm;
    for(nm in G)G[nm].forEach(function(r){for(var i=0;i<r.length;i+=2){var d=(r[i]-lon)*(r[i]-lon)+(r[i+1]-lat)*(r[i+1]-lat);if(d<bd){bd=d;b=nm}}});
    return bd<0.09?b:null}
  function say(t){bars.forEach(function(b){b.querySelector('.stmsg').textContent=t})}
  function useLoc(quiet){
    if(!quiet)say('Finding your location…');
    navigator.geolocation.getCurrentPosition(function(pos){
      (G?Promise.resolve(G):fetch('/assets/states-geo.json').then(function(r){return r.json()}).then(function(j){G=j;return j})).then(function(){
        var st=locate(pos.coords.latitude,pos.coords.longitude);
        if(st){locNote=st;set(st)}
        else if(!quiet){set('national');say('Your location looks to be outside India, so national exams are shown. You can still pick a state from the list.')}
      }).catch(function(){if(!quiet)say('Could not work out your state. Please choose it from the list.')});
    },function(err){if(!quiet)say(err.code===1?'Location permission was not given. Please choose your state from the list.':'Could not get your location. Please choose your state from the list.')},
    {enableHighAccuracy:false,timeout:15000,maximumAge:86400000});
  }
  if(navigator.geolocation){bars.forEach(function(b){var l=b.querySelector('.stloc');if(l){l.hidden=false;l.addEventListener('click',function(){useLoc(false)})}});
    /* Visitors who already allowed location for this site, and have not chosen a filter themselves, get their state picked automatically */
    if(saved===null&&navigator.permissions&&navigator.permissions.query)navigator.permissions.query({name:'geolocation'}).then(function(p){if(p.state==='granted')useLoc(true)}).catch(function(){});}
  apply();
  if(window.MutationObserver){var t;new MutationObserver(function(recs){if(busy)return;
    if(recs.every(function(r){var n=r.target.nodeType===1?r.target:r.target.parentNode;return n&&n.closest&&n.closest('.stbar')}))return;
    clearTimeout(t);t=setTimeout(apply,60)}).observe(main,{childList:true,subtree:true})}
})();

/* Upcoming exams filter: sector, kind, time window and free mock; works together with the state filter */
(function(){
  var box=document.getElementById('upf');if(!box)return;
  var rows=[].slice.call(document.querySelectorAll('li.uprow[data-sec]')),F={sec:'',kind:'',win:''},mock=document.getElementById('uf-mock');
  var sum=document.getElementById('uf-sum'),none=document.getElementById('upf-none');
  var today=new Date();today.setHours(0,0,0,0);
  function ok(r){
    if(F.sec&&r.getAttribute('data-sec')!==F.sec)return false;
    if(F.kind&&r.getAttribute('data-kind')!==F.kind)return false;
    if(mock.checked&&r.getAttribute('data-mock')!=='1')return false;
    if(F.win){var d=r.getAttribute('data-d');if(!d)return false;
      var t=new Date(d+'T00:00:00');if((t-today)/864e5>+F.win)return false}
    return true}
  function run(){
    var shown=0,dated=0;
    rows.forEach(function(r){if(ok(r))r.removeAttribute('data-fhide');else r.setAttribute('data-fhide','1');
      if(r.getAttribute('data-d')&&!r.hasAttribute('data-fhide')&&!r.hasAttribute('data-sthide'))shown++;if(r.getAttribute('data-d')&&!r.hasAttribute('data-sthide'))dated++});
    [].forEach.call(document.querySelectorAll('ul.uplist'),function(u){var p=u.closest('.panel');if(!p)return;
      var vis=[].some.call(u.children,function(c){return !c.hasAttribute('data-fhide')&&!c.hasAttribute('data-sthide')});
      if(vis)p.removeAttribute('data-fhide');else p.setAttribute('data-fhide','1')});
    /* the chosen state's block at the top keeps its heading only while one of its dates is shown */
    var mb=document.querySelector('.stmine'),mh=mb&&mb.querySelector('.sthead:not(.stnat)');
    if(mh){if([].some.call(mb.querySelectorAll('li.uprow'),function(r){return !r.hasAttribute('data-fhide')&&!r.hasAttribute('data-sthide')}))mh.removeAttribute('data-fhide');else mh.setAttribute('data-fhide','1')}
    var any=F.sec||F.kind||F.win||mock.checked;
    sum.textContent=any?('Showing '+shown+' of '+dated+' dates.'):'';
    none.hidden=!(any&&!shown&&!rows.some(function(r){return !r.hasAttribute('data-fhide')&&!r.hasAttribute('data-sthide')}));
    try{localStorage.setItem('a2z-upf',JSON.stringify({sec:F.sec,kind:F.kind,win:F.win,mock:mock.checked}))}catch(e){}
  }
  function paint(){[].forEach.call(box.querySelectorAll('button[data-f]'),function(b){b.setAttribute('aria-pressed',F[b.getAttribute('data-f')]===b.getAttribute('data-v')?'true':'false')})}
  try{var sv=JSON.parse(localStorage.getItem('a2z-upf')||'null');if(sv){F.sec=sv.sec||'';F.kind=sv.kind||'';F.win=sv.win||'';mock.checked=!!sv.mock}}catch(e){}
  box.addEventListener('click',function(ev){var b=ev.target.closest('button[data-f]');if(!b)return;F[b.getAttribute('data-f')]=b.getAttribute('data-v');paint();run()});
  mock.addEventListener('change',run);
  document.getElementById('uf-reset').addEventListener('click',function(){F={sec:'',kind:'',win:''};mock.checked=false;paint();run()});
  [].forEach.call(document.querySelectorAll('.stbar select'),function(s){s.addEventListener('change',function(){setTimeout(run,0)})});
  document.addEventListener('a2z-state',function(){run()});
  [].forEach.call(document.querySelectorAll('.stbar'),function(b){b.addEventListener('click',function(){setTimeout(run,0)})});
  paint();run();setTimeout(run,0);
})();

/* keep the current menu item visible in the sideways-scrolling phone menu; register the service worker so the site can be installed */
(function(){var n=document.querySelector('nav.main'),a=n&&n.querySelector('a[aria-current]');if(n&&a&&n.scrollWidth>n.clientWidth){n.scrollLeft=a.offsetLeft-n.clientWidth/2+a.offsetWidth/2}
if('serviceWorker' in navigator&&location.protocol==='https:'){addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})})}})();

/* Offline use. In the installed app (opened from the home screen) the service worker saves the
   whole site on the phone in the background and keeps it updated; 
   A small bar shows the first download and tells you when you are offline. Mock scores, study plan and quiz streaks
   are saved in this browser, so they work offline and sync to your account when you are back online. */
(function(){
var sw=navigator.serviceWorker;if(!sw||location.protocol!=='https:')return;
var hi=document.documentElement.lang==='hi',app=false;
try{if(/[?&]source=(app|play)/.test(location.search))sessionStorage.setItem('a2zdev-app','1');
app=sessionStorage.getItem('a2zdev-app')==='1'||matchMedia('(display-mode: standalone)').matches||document.referrer.indexOf('android-app://')===0;
if(app)localStorage.setItem('a2zdev-app','1')}catch(e){}
document.documentElement.classList.toggle('a2z-app',app);
function mb(b){return b?Math.max(1,Math.round(b/1e6))+' MB':''}
var bar=null,hideT=0,firstRun=false;
function show(html,stay){if(!bar){bar=document.createElement('div');bar.className='offbar';bar.setAttribute('role','status');document.body.appendChild(bar)}
bar.innerHTML=html+' <button type="button" aria-label="Close">×</button>';bar.hidden=false;bar.querySelector('button').onclick=function(){bar.hidden=true;try{sessionStorage.setItem('a2zdev-offbar','x')}catch(e){}};
clearTimeout(hideT);if(!stay)hideT=setTimeout(function(){bar.hidden=true},5000)}
function hidden(){try{return sessionStorage.getItem('a2zdev-offbar')==='x'}catch(e){return false}}
function render(d){
var box=document.getElementById('ap');if(box)paintApp(box,d);
if(!app||hidden())return;
if(d.s==='saving'&&(d.todo>60||firstRun)){firstRun=true;var pc=Math.floor(100*d.done/Math.max(1,d.total));
show((hi?'ऑफ़लाइन इस्तेमाल के लिए A2Z Prep सेव हो रहा है: ':'Saving A2Z Prep for offline use: ')+'<b>'+pc+'%</b>',true)}
else if(firstRun&&d.s==='done'){firstRun=false;show(hi?'सेव हो गया। अब A2Z Prep बिना इंटरनेट भी चलता है।':'Saved. A2Z Prep now works without internet.')}
else if(firstRun&&(d.s==='partial'||d.s==='nonet')){firstRun=false;show(hi?'पूरा सेव नहीं हो पाया। इंटरनेट मिलने पर A2Z Prep फिर कोशिश करेगा।':'Not everything was saved yet. A2Z Prep tries again when you are online.')}
else if(d.s==='full'){show(hi?'फ़ोन में जगह कम है, इसलिए पूरी साइट सेव नहीं हुई।':'Your phone is low on space, so not everything was saved.',true)}}
function paintApp(box,d){
var st=box.querySelector('#ap-st'),pr=box.querySelector('#ap-pr'),dl=box.querySelector('#ap-dl'),rm=box.querySelector('#ap-rm');
var when=d.checked?new Date(d.checked).toLocaleString('en-IN',{day:'numeric',month:'short',hour:'numeric',minute:'2-digit'}):'';
pr.hidden=d.s!=='saving';if(d.s==='saving'){pr.max=d.total;pr.value=d.done}
dl.disabled=d.s==='saving';rm.hidden=d.s==='off'||d.s==='none';
st.innerHTML=d.s==='saving'?'Saving: <b>'+d.done+' of '+d.total+'</b> pages and files…':
d.s==='done'?'<b>Saved on this device.</b> All '+d.total+' pages and files ('+mb(d.bytes)+') open without internet. Last checked for updates '+when+'.':
d.s==='partial'||d.s==='nonet'?'<b>Partly saved:</b> '+d.done+' of '+d.total+' pages and files. The rest are saved the next time you are online.':
d.s==='full'?'<b>Not enough space</b> on this device to save everything. Free up some space and press Save again.':
d.s==='off'?'The offline copy is turned off. Pages you open are still kept for a while.':
'Not saved yet. Pages you open are kept on this device, but the rest of the site needs internet.';
dl.textContent=d.s==='done'?'Check for updates now':d.s==='none'||d.s==='off'?'Save everything for offline use':'Finish saving'}
sw.addEventListener('message',function(ev){var d=ev.data;if(d&&d.t==='offline')render(d)});
sw.ready.then(function(reg){var w=reg.active;if(!w)return;
var box=document.getElementById('ap');
if(box){box.querySelector('#ap-dl').onclick=function(){w.postMessage({t:'save'});try{localStorage.removeItem('a2zdev-offline')}catch(e){}if(navigator.storage&&navigator.storage.persist)navigator.storage.persist()};
box.querySelector('#ap-rm').onclick=function(){if(confirm('Remove the offline copy of A2Z Prep from this device? Your scores and study plan are kept.')){w.postMessage({t:'clear'});try{localStorage.setItem('a2zdev-offline','off')}catch(e){}}};
w.postMessage({t:'status'})}
var off=false;try{off=localStorage.getItem('a2zdev-offline')==='off'}catch(e){}
if(app&&!off){w.postMessage({t:'sync'});if(navigator.storage&&navigator.storage.persist)navigator.storage.persist()}});
function net(){if(navigator.onLine===false){document.documentElement.classList.add('a2z-offline');if(app||document.getElementById('ap'))show(hi?'आप ऑफ़लाइन हैं। सेव किए गए पेज चलते रहेंगे।':'You are offline. Saved pages still work.')}else document.documentElement.classList.remove('a2z-offline')}
addEventListener('offline',net);addEventListener('online',net);if(navigator.onLine===false)addEventListener('load',net);
})();

/* ---- share/follow block, recently opened pages (continue where you left off), exam countdowns ---- */
(function(){
  var IG='https://www.instagram.com/a2zprep.in/',TG=window.A2Z_TG||'';
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  // labels by page language; the share text itself comes from the page
  var LB={en:{cp:'Copy link',more:'More apps',done:'Copied. Paste it in any app.',fail:'Copy this: ',lead:'Found this useful? Share it with your study group.',ig:'A new quiz Reel every evening at 7 pm.',fol:'Follow @a2zprep.in',row:'Share with a friend:'},
    hi:{cp:'लिंक कॉपी करें',more:'और ऐप्स',done:'कॉपी हो गया। किसी भी ऐप में पेस्ट करें।',fail:'यह कॉपी करें: ',lead:'काम का लगा? अपने स्टडी ग्रुप में शेयर करें।',ig:'हर शाम 7 बजे Instagram पर नई क्विज़ रील।',fol:'@a2zprep.in को फ़ॉलो करें',row:'दोस्त को भेजें:'},
    ml:{cp:'ലിങ്ക് പകർത്തുക',more:'മറ്റ് ആപ്പുകൾ',done:'പകർത്തി. ഏത് ആപ്പിലും പേസ്റ്റ് ചെയ്യാം.',fail:'ഇത് പകർത്തുക: ',lead:'ഉപകാരപ്പെട്ടോ? കൂട്ടുകാരുമായി പങ്കിടൂ.',ig:'എല്ലാ വൈകുന്നേരവും 7 മണിക്ക് Instagram-ൽ പുതിയ ക്വിസ് റീൽ.',fol:'@a2zprep.in ഫോളോ ചെയ്യൂ',row:'കൂട്ടുകാർക്ക് അയയ്ക്കൂ:'}};
  function lb(el){var l=((el&&el.closest&&el.closest('[lang]'))||document.documentElement).getAttribute('lang')||'en';return LB[l.slice(0,2)]||LB.en}
  // every shared link says where it was shared from (utm_source) and what was shared (utm_campaign), so visits from shares can be counted
  var RX=/https:\/\/www\.a2zprep\.in[^\s]*/g;
  function camp(){var s=location.pathname.split('/').filter(Boolean);return s[0]==='hi'||s[0]==='ml'?(s[0]+'-'+(s[1]||'home')):(s[0]||'home')}
  function tag(u,src,c){var h=u.indexOf('#'),b=h<0?u:u.slice(0,h),a=h<0?'':u.slice(h);return b+(b.indexOf('?')<0?'?':'&')+'utm_source='+src+'&utm_medium=social&utm_campaign='+encodeURIComponent(c)+a}
  function parts(text){text=String(text);var m=text.match(RX),u=m?m[m.length-1]:'https://www.a2zprep.in'+location.pathname;if(!m)text=text+' '+u;return {all:text,u:u,t:text.replace(u,'').replace(/[\s:–-]+$/,'').trim()}}
  function msg(text,src,c){var p=parts(text);return p.all.replace(p.u,tag(p.u,src,c))}
  function links(text,c){var p=parts(text);return {wa:'https://wa.me/?text='+encodeURIComponent(msg(text,'whatsapp',c)),tg:'https://t.me/share/url?url='+encodeURIComponent(tag(p.u,'telegram',c))+'&text='+encodeURIComponent(p.t)}}
  var NS=!!navigator.share;
  window.a2zShare=function(text,lead,c){
    c=c||camp();var k=links(text,c),L=lb(null);
    return '<div class="share-box" data-sht="'+esc(text)+'" data-shc="'+esc(c)+'">'+(lead===''?'':'<p class="sb-h">'+esc(lead||L.lead)+'</p>')+'<div class="btns">'
      +'<a class="btn wa" target="_blank" rel="noopener" data-shm="whatsapp" href="'+k.wa+'">WhatsApp</a>'
      +'<a class="btn tg" target="_blank" rel="noopener" data-shm="telegram" href="'+k.tg+'">Telegram</a>'
      +(NS?'<button class="btn ghost" type="button" data-sh="more">'+L.more+'</button>':'')
      +'<button class="btn ghost" type="button" data-sh="cp">'+L.cp+'</button>'
      +'</div><p class="small sb-msg" aria-live="polite"></p><p class="small muted">'+L.ig+' <a target="_blank" rel="noopener" href="'+IG+'">'+L.fol+'</a>'+(TG?' · <a target="_blank" rel="noopener" href="'+TG+'">Telegram</a>':'')+'</p></div>'};
  // a one-line version for lists, such as each item on the latest jobs page
  function row(el){var text=el.getAttribute('data-shx'),c=el.getAttribute('data-shc')||camp(),k=links(text,c),L=lb(el);
    el.setAttribute('data-sht',text);el.setAttribute('data-shc',c);
    el.innerHTML='<span class="muted">'+L.row+'</span> <a target="_blank" rel="noopener" data-shm="whatsapp" href="'+k.wa+'">WhatsApp</a> · <a target="_blank" rel="noopener" data-shm="telegram" href="'+k.tg+'">Telegram</a> · '
      +(NS?'<button type="button" class="linkbtn" data-sh="more">'+L.more+'</button>':'<button type="button" class="linkbtn" data-sh="cp">'+L.cp+'</button>')+' <span class="sb-msg" aria-live="polite"></span>'}
  document.querySelectorAll('[data-share]').forEach(function(el){var L=lb(el);el.innerHTML=window.a2zShare(el.getAttribute('data-share'),el.hasAttribute('data-lead')?el.getAttribute('data-lead'):L.lead,el.getAttribute('data-shc'))});
  document.querySelectorAll('[data-shx]').forEach(row);
  function track(m,c){try{(window.dataLayer=window.dataLayer||[]).push({event:'share',method:m,content_type:c,item_id:location.pathname})}catch(e){}}
  document.addEventListener('click',function(ev){var t=ev.target.closest&&ev.target.closest('[data-sh],[data-shm]');if(!t)return;var box=t.closest('[data-sht]');if(!box)return;
    var text=box.getAttribute('data-sht'),c=box.getAttribute('data-shc')||camp(),L=lb(box),out=box.querySelector('.sb-msg'),how=t.getAttribute('data-sh');
    if(!how){track(t.getAttribute('data-shm'),c);return}
    if(how==='more'){var p=parts(text);track('native',c);navigator.share({text:p.t,url:tag(p.u,'native',c)}).catch(function(){});return}
    var m=msg(text,'copy',c);track('copy',c);
    var ok=function(){if(out)out.textContent=L.done},no=function(){if(out)out.textContent=L.fail+m};
    var old=function(){try{var a=document.createElement('textarea');a.value=m;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();var r=document.execCommand('copy');a.remove();r?ok():no()}catch(e){no()}};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(m).then(ok,old);else old()});

  // remember what this visitor opens
  var K='a2z-recent',p=location.pathname,kind=null;
  var rules=[[/^\/mock-tests\/[^/]+\/$/,'Mock test'],[/^\/school\/class-\d+\/(maths|science)\/[^/]+\/$/,'Lesson'],[/^\/study\/[^/]+\/$/,'Study notes'],[/^\/study-material\/[^/]+\/$/,'Study material'],
    [/^\/kids\/[^/]+\/$/,'Kids game'],[/^\/[a-z0-9-]+\/practice\/$/,'Practice'],[/^\/[a-z0-9-]+\/syllabus\/$/,'Syllabus'],[/^\/daily-quiz\/$/,'Daily quiz'],[/^\/current-affairs\/([^/]+\/)?$/,'Current affairs'],[/^\/latest-jobs\/$/,'Latest jobs']];
  rules.forEach(function(r){if(!kind&&r[0].test(p))kind=r[1]});
  if(!kind&&document.querySelector('.uphi, .gfacts, [data-guide]'))kind='Exam guide';
  function load(){try{return JSON.parse(localStorage.getItem(K)||'[]')||[]}catch(e){return []}}
  if(kind){var t=(document.title||'').replace(/\s*\|\s*A2Z Prep.*$/,'').replace(/^A2Z Prep\s*[–-]\s*/,'');
    var L=load().filter(function(x){return x.p!==p});L.unshift({p:p,t:t.slice(0,90),k:kind,d:Date.now()});try{localStorage.setItem(K,JSON.stringify(L.slice(0,8)))}catch(e){}}
  var box=document.getElementById('resume');
  if(box){var R=load().filter(function(x){return x.p!==p}).slice(0,4);
    if(R.length){var ago=function(d){var m=Math.round((Date.now()-d)/60000);return m<60?(m<2?'just now':m+' min ago'):m<1440?Math.round(m/60)+' h ago':Math.round(m/1440)+' d ago'};
      box.innerHTML='<div class="wrap"><div class="resume"><h2>Continue where you left off</h2><ul>'+R.map(function(x){return '<li><a href="'+esc(x.p)+'"><span class="rk">'+esc(x.k)+'</span><span class="rt">'+esc(x.t)+'</span><span class="ra">'+ago(x.d)+'</span></a></li>'}).join('')+'</ul></div></div>';box.hidden=false}}

  // countdowns: <span class="cdown" data-d="YYYY-MM-DD" data-end="YYYY-MM-DD">
  var now=new Date(),today=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate());
  document.querySelectorAll('.cdown').forEach(function(el){var a=el.getAttribute('data-d').split('-'),s=Date.UTC(+a[0],a[1]-1,+a[2]),e2=el.getAttribute('data-end');
    var en=e2?(function(b){return Date.UTC(+b[0],b[1]-1,+b[2])})(e2.split('-')):s,n=Math.round((s-today)/864e5),ev=el.getAttribute('data-ev')||'';
    var hi=!!el.closest('[lang=hi]'),txt=hi?(n>1?n+' दिन बाकी':n===1?'कल':n===0?'आज':(today<=en?'जारी है':'')):(n>1?n+' days to go':n===1?'Tomorrow':n===0?'Today':(today<=en?'On now':''));
    if(!txt){el.remove();return}el.innerHTML='<b>'+txt+'</b>'+(ev?' · '+esc(ev):'');el.classList.add(n<=7?'soon':'later')});
})();

/* reset saved data + refresh cached files */
(function(){document.addEventListener('click',function(ev){var b=ev.target.closest&&ev.target.closest('[data-reset]');if(!b)return;
if(!confirm('Reset A2Z Prep on this device?\n\nThis clears your saved mock scores, study plan ticks, quiz streaks and recent pages, and the offline copy of the site, and reloads the latest version. The app saves the offline copy again the next time you open it online.'))return;
b.disabled=true;b.textContent='Resetting…';
try{Object.keys(localStorage).forEach(function(k){if(/^a2z|^mathsplay/.test(k))localStorage.removeItem(k)});sessionStorage.clear()}catch(e){}
var jobs=[];
if(window.caches&&caches.keys)jobs.push(caches.keys().then(function(ks){return Promise.all(ks.map(function(k){return caches.delete(k)}))}));
if(navigator.serviceWorker&&navigator.serviceWorker.getRegistrations)jobs.push(navigator.serviceWorker.getRegistrations().then(function(rs){return Promise.all(rs.map(function(r){return r.unregister()}))}));
['/assets/site.css','/assets/site.js','/assets/tools.js','/assets/mock.js','/assets/planner.js','/assets/search.json','/assets/planner.json',location.pathname].forEach(function(u){jobs.push(fetch(u,{cache:'reload'}).catch(function(){}))});
Promise.all(jobs.map(function(p){return p.catch(function(){})})).then(function(){location.reload()});
})})();
/* Report a question issue: copies the question details, then opens a DM to A2Z Prep on Instagram */
(function(){
function clean(s){return String(s||'').replace(/\s+/g,' ').trim().slice(0,160)}
function report(qtext,ref,btn){
  var msg='Question issue on A2Z Prep\nPage: '+location.origin+location.pathname+(ref?'#'+ref:'')+'\nQuestion: '+clean(qtext)+'\nWhat is wrong: ';
  function done(ok){var t=btn.nextElementSibling&&btn.nextElementSibling.classList.contains('rq-note')?btn.nextElementSibling:document.createElement('span');t.className='rq-note small';t.textContent=ok?' Details copied. Paste them in the Instagram message and tell us what is wrong.':' Send us this page link and the question on Instagram.';if(!t.parentNode)btn.after(t)}
  try{navigator.clipboard.writeText(msg).then(function(){done(true)},function(){done(false)})}catch(e){done(false)}
  window.open('https://ig.me/m/a2zprep.in','_blank','noopener');
}
window.a2zRQ=function(btn){var b=btn.closest('article,.mk-s,.sq,.panel,.bq,li')||document.body,q=b.querySelector('.qtext,.mk-q,.sq-q,.bq-q')||b.querySelector('p'),m=b.querySelector('.muted');report((m&&b.classList.contains('mk-s')?m.textContent+' | ':'')+(q?q.textContent:''),b.id||'',btn)};
function add(d){if(d.querySelector('.rq'))return;var p=document.createElement('p');p.className='rq-wrap';p.innerHTML='<button type="button" class="rq" onclick="a2zRQ(this)">⚑ Report an issue with this question</button>';d.appendChild(p)}
document.addEventListener('toggle',function(ev){var d=ev.target;if(d.open&&d.matches&&d.matches('details.sol,details.bq-a'))add(d)},true);
})();
/* arrows on sideways chip rows (section menus, practice tabs) */
(function(){document.querySelectorAll('nav.ctoc, .picks.psecs').forEach(function(n){if(n.parentNode.classList.contains('hsw'))return;
var w=document.createElement('div');w.className='hsw';n.parentNode.insertBefore(w,n);w.appendChild(n);n.classList.add('hsx');
function b(c,t,lab,d){var x=document.createElement('button');x.type='button';x.className='navarr '+c;x.textContent=t;x.setAttribute('aria-label',lab);x.onclick=function(){n.scrollBy({left:d*Math.max(160,n.clientWidth*.7),behavior:'smooth'})};w.appendChild(x)}
b('l','‹','Scroll left',-1);b('r','›','More',1);
function up(){var m=n.scrollWidth-n.clientWidth;w.classList.toggle('more-r',m>4&&n.scrollLeft<m-4);w.classList.toggle('more-l',n.scrollLeft>4)}
n.addEventListener('scroll',up,{passive:true});window.addEventListener('resize',up);up();setTimeout(up,400)})})();
/* Practice pages: long topics show 10 questions first; one tap shows the rest */
(function(){document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.morebtn');if(!b)return;var s=document.getElementById(b.getAttribute('data-st'));if(s){s.classList.remove('cap');b.remove()}})})();
/* Header: slides away while scrolling down so the page has room, comes back on any scroll up; always shown near the top and while anything in it has focus (search box, menu by keyboard) */
(function(){var hd=document.querySelector('header.site'),R=document.documentElement;if(!hd||!window.requestAnimationFrame)return;
var last=Math.max(0,window.pageYOffset||0),acc=0,tick=false,off=false;
function set(h){if(h===off)return;off=h;hd.classList.toggle('tuck',h);R.classList.toggle('hd-tuck',h)}
function busy(){var a=document.activeElement;return !!(a&&a!==document.body&&hd.contains(a))||!!hd.querySelector('.nmore[open]')}
function run(){tick=false;var max=Math.max(0,R.scrollHeight-window.innerHeight),y=Math.min(max,Math.max(0,window.pageYOffset||0)),d=y-last;last=y;
if(y<=hd.offsetHeight||busy()){acc=0;set(false);return}
if(d*acc<0)acc=0;acc+=d;if(acc>12)set(true);else if(acc<-12)set(false)}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(run)}},{passive:true});
hd.addEventListener('focusin',function(){acc=0;set(false)})})();

/* Menu: "More" closes on a tap outside it, on Escape, and when the page is scrolled well past it */
(function(){var m=document.querySelector('.nmore');if(!m)return;var s=m.querySelector('summary'),y0=0;
m.addEventListener('toggle',function(){y0=window.pageYOffset||0});
document.addEventListener('click',function(e){if(m.open&&!m.contains(e.target))m.open=false});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.open){m.open=false;s.focus()}});
m.addEventListener('focusout',function(e){if(m.open&&e.relatedTarget&&!m.contains(e.relatedTarget))m.open=false});
window.addEventListener('scroll',function(){if(m.open&&Math.abs((window.pageYOffset||0)-y0)>160)m.open=false},{passive:true})})();
