
var CUR = 5;   /* substituted from CURRENT at build time */

// Measure the trace so the draw-on covers exactly its own length.
(function(){
  var p=document.querySelector('.trace-ink');
  if(!p||!p.getTotalLength)return;
  try{var L=Math.ceil(p.getTotalLength());p.style.setProperty('--len',L);}catch(e){}
})();
// Long tails start open, and close only where the screen is short.
(function(){
  if(!window.matchMedia || !matchMedia('(max-width:700px)').matches) return;
  ['moreStations','moreFields'].forEach(function(id){
    var d=document.getElementById(id); if(d) d.open=false; });
})();

// The 21 stations draw as you scroll: the rail extends, each tick lands as it is
// passed. Enhancement only — without this the page renders the finished trace.
(function(){
  if(!('IntersectionObserver' in window)) return;
  if(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var lists=[].slice.call(document.querySelectorAll('.stns:not(.stns-tail)'));
  if(!lists.length) return;
  lists.forEach(function(l){ l.classList.add('drawing'); l.style.setProperty('--draw','0'); });

  var ticking=false;
  function frame(){
    ticking=false;
    var vh=window.innerHeight;
    lists.forEach(function(list){
      var r=list.getBoundingClientRect();
      // the pen sits two-thirds down the viewport; progress is how far the list
      // has travelled past it
      var line=vh*0.66;
      var p=(line-r.top)/Math.max(r.height,1);
      p=Math.max(0,Math.min(1,p));
      list.style.setProperty('--draw',p.toFixed(3));
      var y=r.top+r.height*p;
      [].forEach.call(list.querySelectorAll('.stn'),function(li){
        var t=li.getBoundingClientRect().top+14;
        li.classList.toggle('is-passed', t<=y+2);
      });
      if(p>=1) { list.classList.remove('drawing'); list.style.removeProperty('--draw'); }
    });
  }
  function onScroll(){ if(!ticking){ ticking=true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll',onScroll,{passive:true});
  window.addEventListener('resize',onScroll);
  // a closed <details> changes the list height, so redraw when it opens
  [].forEach.call(document.querySelectorAll('.more'),function(d){
    d.addEventListener('toggle',onScroll); });
  frame();
})();

// Sticky bar: appears past the first screen, tracks where you are, and opens the
// menu from either control. A page that sets data-fixed keeps its own label
// instead of tracking scroll.
(function(){
  var bar=document.getElementById('railbar'); if(!bar) return;
  var head=document.querySelector('.hero') || document.querySelector('.dpage-head');
  if(!head) return;
  var where=document.getElementById('railWhere'),
      menu=document.getElementById('railMenu'),
      tog=document.getElementById('railToggle'),
      burg=document.getElementById('railBurger'),
      fixed=bar.hasAttribute('data-fixed'),
      ctrls=[tog,burg].filter(Boolean);
  var secs=[].slice.call(document.querySelectorAll('main section[id]'));

  function setOpen(open){
    menu.hidden=!open;
    ctrls.forEach(function(c){ c.setAttribute('aria-expanded',String(open)); });
  }
  function close(){ setOpen(false); }
  ctrls.forEach(function(c){
    c.addEventListener('click',function(){ setOpen(menu.hidden); });
  });
  menu.addEventListener('click',function(e){ if(e.target.closest('a')) close(); });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape' && !menu.hidden){ close(); (burg||tog).focus(); } });
  // a click outside the bar closes it
  document.addEventListener('click',function(e){
    if(!menu.hidden && !bar.contains(e.target)) close(); });

  function onScroll(){
    var past=window.scrollY > head.offsetTop+head.offsetHeight-80;
    if(past===bar.hidden){ bar.hidden=!past; if(!past) close(); }
    if(!past || fixed) return;
    var y=window.scrollY+140, cur=null;
    for(var i=0;i<secs.length;i++){ if(secs[i].offsetTop<=y) cur=secs[i]; }
    if(cur){ var h=cur.querySelector('h2');
      where.textContent = h ? h.textContent : 'Station ' + CUR + ' \u00B7 now'; }
  }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
})();

// Pie readout: name, share and rank follow the pointer, tap or arrow keys.
(function(){
  var pie=document.querySelector('.pie'); if(!pie) return;
  var slices=[].slice.call(pie.querySelectorAll('.slice'));
  var name=document.getElementById('ro-name'), pct=document.getElementById('ro-pct'),
      rank=document.getElementById('ro-rank'), box=document.getElementById('readout');
  function activate(el){
    if(!el) return;
    slices.forEach(function(s){ s.classList.toggle('is-active', s===el); });
    pie.classList.add('has-active');
    name.textContent=el.dataset.name;
    pct.textContent=el.dataset.pct;
    var i=+el.dataset.rank;
    rank.textContent=(i===1?'Largest field \u00B7 ':'')+'rank '+i+' of '+slices.length;
    // the readout takes the slice's own ink, so name and wedge always agree
    if(box) box.classList.toggle('is-out',!el.classList.contains('slice--in'));
  }
  pie.addEventListener('pointerover',function(e){
    var t=e.target.closest('.slice'); if(t) activate(t);});
  pie.addEventListener('click',function(e){
    var t=e.target.closest('.slice'); if(t) activate(t);});
  // arrow keys step through slices once the figure has focus
  pie.setAttribute('tabindex','0');
  pie.addEventListener('keydown',function(e){
    var i=slices.findIndex(function(s){return s.classList.contains('is-active');});
    if(e.key==='ArrowRight'||e.key==='ArrowDown'){activate(slices[(i+1)%slices.length]);e.preventDefault();}
    if(e.key==='ArrowLeft'||e.key==='ArrowUp'){activate(slices[(i-1+slices.length)%slices.length]);e.preventDefault();}
  });
  activate(slices[0]);
})();
