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
      var qual=$('#f-qual').value,age=+$('#f-age').value,rel=+$('#f-cat').value;
      var rows=D.map(function(r){
        var ok=true,why=r.nomax?'No upper age limit':'Age limit '+r.min+'–'+(r.max+rel);
        if(RANK[qual]<RANK[r.q]){ok=false;why='Needs '+QL[r.q]}
        else if(age<r.min){ok=false;why='Minimum age '+r.min}
        else if(age>r.max+rel){ok=false}
        return {r:r,ok:ok,why:why};
      }).sort(function(a,b){return b.ok-a.ok});
      var n=rows.filter(function(x){return x.ok}).length;
      $('#f-sum').textContent=n?('You can apply for '+n+' of '+D.length+' exam routes as a '+QL[qual]+' aged '+age+'.'):'None of these fit yet. The reasons are shown below; more open up after your next qualification.';
      $('#f-res').innerHTML=rows.map(function(x){var r=x.r;return '<div class="fcard'+(x.ok?'':' no')+'"><div class="top"><b>'+r.label+'</b><span class="st '+(x.ok?'y':'n')+'">'+(x.ok?'You can apply':'Not eligible')+'</span></div><p>'+r.desc+'</p><p class="small">Starting pay <b>'+r.pay+'</b> · '+x.why+'</p><a href="'+r.url+'">Read the exam guide →</a></div>'}).join('');
    };
    ['#f-qual','#f-age','#f-cat'].forEach(function(s){$(s).addEventListener('input',run)});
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
