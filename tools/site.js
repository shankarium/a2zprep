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
    var ans=store.get();
    var score=$('#score');
    var upd=function(){
      if(!score)return;
      var ids=qs.map(function(q){return q.id}),att=0,cor=0;
      ids.forEach(function(id){if(ans[id]){att++;if(ans[id].ok)cor++}});
      $('#sc-att').textContent=att+' / '+ids.length;$('#sc-cor').textContent=cor;
      $('#sc-acc').textContent=att?Math.round(cor/att*100)+'%':'–';
    };
    var mark=function(q,pick,save){
      var a=+q.getAttribute('data-a');
      $$('.opt',q).forEach(function(b,i){b.disabled=true;if(i===a)b.classList.add('right');else if(i===pick)b.classList.add('wrong')});
      var r=$('.ans',q);if(r&&pick!==a&&pick>=0)r.insertAdjacentHTML('afterbegin','Not quite. ');
      if(r&&pick===a)r.classList.add('ok');
      var d=$('details.sol',q);if(d)d.open=true;
      if(save){ans[q.id]={pick:pick,ok:pick===a};store.set(ans)}
      upd();
    };
    qs.forEach(function(q){
      $$('.opt',q).forEach(function(b,i){b.addEventListener('click',function(){if(!b.disabled)mark(q,i,true)})});
      if(ans[q.id])mark(q,ans[q.id].pick,false);
    });
    var reset=$('#sc-reset');
    if(reset)reset.addEventListener('click',function(){qs.forEach(function(q){delete ans[q.id]});store.set(ans);location.reload()});
    upd();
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
      $('#f-res').innerHTML=rows.map(function(x){var r=x.r;return '<div class="fcard'+(x.ok?'':' no')+'"><div class="top"><b>'+r.label+'</b><span class="st '+(x.ok?'y':'n')+'">'+(x.ok?'You can apply':'Not eligible')+'</span></div><p>'+r.desc+'</p><p class="small">Starting pay <b>'+r.pay+'</b> · '+x.why+'</p><a href="'+r.url+'">Read the exam guide →</a></div>'}).join('');
    };
    ['#f-qual','#f-age','#f-cat','#f-dob','#f-on'].forEach(function(s){$(s).addEventListener('input',run)});$('#f-age').addEventListener('input',function(){$('#f-dob').value=''});
    var p=new URLSearchParams(location.search).get('q');if(p&&RANK[p]){$('#f-qual').value=p;if(p!=='grad')$('#f-age').value=p==='10'?18:19}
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
    loading=fetch('/assets/search.json').then(function(r){return r.json()}).then(function(d){idx=d.map(function(x){x._t=x.t.toLowerCase();x._k=x.k.toLowerCase();x._s=(x.t+' '+x.a+' '+x.d+' '+x.k).toLowerCase();return x});return idx}).catch(function(){idx=[];return idx});return loading}
  var RANK={'Exam guide':0,'Syllabus & pattern':1,'Admit card & result':2,'Practice':3,'Study material':2,'Page':4};
  function find(q){q=q.toLowerCase().replace(/[^a-z0-9 +]/g,' ').trim();if(!q)return[];var ws=q.split(/\s+/);
    var out=[];idx.forEach(function(x){var sc=0;for(var i=0;i<ws.length;i++){var w=ws[i];if(x._s.indexOf(w)<0)return;if(x._t.indexOf(w)>=0)sc+=3;if((' '+x._t).indexOf(' '+w)>=0)sc+=2;if(w.length>2&&x._k.indexOf(w)>=0)sc+=4}
      out.push([sc-(RANK[x.k]||0)*0.5,x])});
    out.sort(function(a,b){return b[0]-a[0]});return out.map(function(o){return o[1]})}
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  forms.forEach(function(f){
    var inp=f.querySelector('input'),ul=f.querySelector('.sres'),full=f.hasAttribute('data-full'),sel=-1,res=[];
    function close(){if(full)return;ul.hidden=true;inp.setAttribute('aria-expanded','false');sel=-1}
    function draw(){var q=inp.value;res=find(q).slice(0,full?40:8);sel=-1;
      if(!q.trim()){ul.innerHTML='';close();return}
      ul.innerHTML=res.length?res.map(function(x,i){return '<li role="option" id="'+ul.id+'-'+i+'"><a href="'+x.u+'"><b>'+esc(x.t)+'</b><span>'+esc(x.k)+'</span></a></li>'}).join('')+(full?'':'<li class="sall"><a href="/search/?q='+encodeURIComponent(q)+'">See all results</a></li>')
        :'<li class="snone">No match. Try an exam name, such as "CGL" or "NEET".</li>';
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
    var b=new URLSearchParams(location.search).get('b'),d={};
    try{d=JSON.parse(r.getAttribute('data-books'))}catch(e){}
    var x=b&&d[b];
    if(x){
      var esc=function(s){var t=document.createElement('span');t.textContent=s;return t.innerHTML};
      var bar=r.querySelector('.bookbar');bar.hidden=false;
      bar.innerHTML='Reading the <a href="/study-material/'+b+'/">'+esc(x[0])+' study material</a> · topic '+x[5]+' of '+x[6];
      var h=x[1]?'<a class="pv" href="'+x[1]+'?b='+b+'"><span>Previous</span>'+esc(x[2])+'</a>':'<a class="pv" href="/study-material/'+b+'/"><span>Back to</span>Contents</a>';
      h+=x[3]?'<a class="nx" href="'+x[3]+'?b='+b+'"><span>Next</span>'+esc(x[4])+'</a>':'<a class="nx" href="/study-material/'+b+'/"><span>Finished</span>Back to contents</a>';
      r.querySelector('.pn').innerHTML=h;
      r.querySelectorAll('.rtoc ol a').forEach(function(a){a.setAttribute('href',a.getAttribute('href')+'?b='+b)});
      try{localStorage.setItem('a2z-last-'+b,location.pathname)}catch(e){}
    }
  }
  var s=document.querySelector('[data-start]');
  if(s){var bk=s.getAttribute('data-start'),p=null;try{p=localStorage.getItem('a2z-last-'+bk)}catch(e){}
    if(p){var a=document.createElement('a');a.className='btn';a.href=p+'?b='+bk;a.textContent='Continue where you left off';s.parentNode.insertBefore(a,s);s.className='btn ghost'}}
})();
