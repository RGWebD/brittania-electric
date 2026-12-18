(function(){
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var intro=document.getElementById('intro');
if(intro){
  var seen=false;try{seen=sessionStorage.getItem('beIntro')==='1'}catch(e){}
  if(seen||RM){intro.remove()}
  else{
    try{sessionStorage.setItem('beIntro','1')}catch(e){}
    var end=function(){intro.classList.add('done');setTimeout(function(){intro.remove()},600);document.removeEventListener('keydown',end)};
    intro.addEventListener('click',end);document.addEventListener('keydown',end);
    setTimeout(end,2200);
  }
}
var hdr=document.querySelector('.hdr'),prog=document.getElementById('progress');
function onScroll(){
  var y=window.scrollY||0;
  if(hdr)hdr.classList.toggle('scrolled',y>40);
  var h=document.documentElement.scrollHeight-window.innerHeight;
  if(prog)prog.style.width=(h>0?(y/h*100):0)+'%';
  trace();
}
window.addEventListener('scroll',onScroll,{passive:true});
var burger=document.querySelector('.burger'),mm=document.getElementById('mmenu');
if(burger&&mm){
  var setM=function(open){mm.classList.toggle('open',open);burger.setAttribute('aria-expanded',open?'true':'false');document.body.style.overflow=open?'hidden':''};
  burger.addEventListener('click',function(){setM(!mm.classList.contains('open'))});
  mm.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setM(false)})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&mm.classList.contains('open'))setM(false)});
}
var rvs=document.querySelectorAll('.rv');
if(RM||!('IntersectionObserver' in window)){rvs.forEach(function(el){el.classList.add('in')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});rvs.forEach(function(el){io.observe(el)})}
var counters=document.querySelectorAll('[data-count]');
function runCount(el){
  var target=parseFloat(el.getAttribute('data-count')),dec=parseInt(el.getAttribute('data-dec')||'0',10),suf=el.getAttribute('data-suffix')||'',pre=el.getAttribute('data-prefix')||'';
  if(RM){el.textContent=pre+target.toFixed(dec)+suf;return}
  var t0=null,dur=1400;
  function step(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/dur);var e=1-Math.pow(1-p,3);el.textContent=pre+(target*e).toFixed(dec)+suf;if(p<1)requestAnimationFrame(step)}
  requestAnimationFrame(step);
}
if('IntersectionObserver' in window){var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){runCount(e.target);cio.unobserve(e.target)}})},{threshold:.4});counters.forEach(function(c){cio.observe(c)})}else{counters.forEach(runCount)}
document.querySelectorAll('.slides').forEach(function(box){
  var slides=box.querySelectorAll('.slide'),dots=box.querySelectorAll('.sl-dots i'),i=0,timer=null;
  function show(n){i=(n+slides.length)%slides.length;slides.forEach(function(s,k){s.classList.toggle('on',k===i)});dots.forEach(function(d,k){d.classList.toggle('on',k===i)})}
  function stop(){if(timer)clearInterval(timer)}
  function start(){if(RM||slides.length<2)return;stop();timer=setInterval(function(){show(i+1)},5000)}
  var p=box.querySelector('.prev'),n=box.querySelector('.next');
  if(p)p.addEventListener('click',function(){show(i-1);start()});
  if(n)n.addEventListener('click',function(){show(i+1);start()});
  box.addEventListener('mouseenter',stop);box.addEventListener('mouseleave',start);
  box.addEventListener('focusin',stop);box.addEventListener('focusout',start);
  var sx=null;box.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
  box.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){show(i+(dx<0?1:-1));start()}sx=null});
  show(0);start();
});
var stepsWrap=document.querySelector('.steps');
function trace(){
  if(!stepsWrap)return;
  var r=stepsWrap.getBoundingClientRect(),vh=window.innerHeight;
  var p=RM?1:Math.max(0,Math.min(1,(vh*0.85-r.top)/(vh*0.55)));
  var tr=stepsWrap.querySelector('.trace i');if(tr)tr.style.setProperty('--p',p);
  var steps=stepsWrap.querySelectorAll('.step');
  steps.forEach(function(s,k){s.classList.toggle('lit',p>=(k+0.5)/steps.length)});
}
var cv=document.querySelector('.hero canvas');
if(cv&&!RM){
  var ctx=cv.getContext('2d'),W,H,parts=[];
  function size(){W=cv.width=cv.offsetWidth;H=cv.height=cv.offsetHeight}
  size();window.addEventListener('resize',size);
  for(var k=0;k<46;k++)parts.push({x:Math.random(),y:Math.random(),r:Math.random()*2+0.6,v:Math.random()*0.25+0.05,a:Math.random()});
  (function loop(){
    ctx.clearRect(0,0,W,H);
    parts.forEach(function(p){
      p.y-=p.v/100;p.a+=0.02;if(p.y<-0.02){p.y=1.02;p.x=Math.random()}
      var al=0.35+0.35*Math.sin(p.a);
      ctx.beginPath();ctx.arc(p.x*W,p.y*H,p.r,0,Math.PI*2);ctx.fillStyle=(p.r>1.8?'rgba(255,201,40,':'rgba(120,200,255,')+al+')';ctx.fill();
    });
    requestAnimationFrame(loop);
  })();
}
document.querySelectorAll('[data-live]').forEach(function(el){
  function upd(){
    var now=new Date();
    var t=now.toLocaleTimeString('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'});
    var d=now.toLocaleDateString('en-US',{timeZone:'America/New_York',weekday:'long',month:'long',day:'numeric'});
    el.textContent=d+' \u00b7 '+t+' \u00b7 24/7 emergency availability';
  }
  upd();setInterval(upd,30000);
});
var gal=document.querySelectorAll('.gal button');
if(gal.length){
  var lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo viewer');
  lb.innerHTML='<button class="x" aria-label="Close">\u00d7</button><button class="p" aria-label="Previous photo">\u2039</button><img alt="" src="assets/img/logo.png"><button class="n" aria-label="Next photo">\u203a</button>';
  lb.querySelector('img').style.display='none';document.body.appendChild(lb);
  var img=lb.querySelector('img'),cur=0,last=null;
  function open(k){cur=(k+gal.length)%gal.length;var src=gal[cur].querySelector('img');img.style.display='';img.src=src.getAttribute('data-full')||src.currentSrc||src.src;img.alt=src.alt;lb.classList.add('open');document.body.style.overflow='hidden';lb.querySelector('.x').focus()}
  function close(){lb.classList.remove('open');document.body.style.overflow='';if(last)last.focus()}
  gal.forEach(function(b,k){b.addEventListener('click',function(){last=b;open(k)})});
  lb.querySelector('.x').addEventListener('click',close);
  lb.querySelector('.p').addEventListener('click',function(){open(cur-1)});
  lb.querySelector('.n').addEventListener('click',function(){open(cur+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  document.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')open(cur-1);if(e.key==='ArrowRight')open(cur+1);
    if(e.key==='Tab'){var f=lb.querySelectorAll('button');var first=f[0],lst=f[f.length-1];if(e.shiftKey&&document.activeElement===first){e.preventDefault();lst.focus()}else if(!e.shiftKey&&document.activeElement===lst){e.preventDefault();first.focus()}}});
  var ts=null;lb.addEventListener('touchstart',function(e){ts=e.touches[0].clientX},{passive:true});
  lb.addEventListener('touchend',function(e){if(ts===null)return;var dx=e.changedTouches[0].clientX-ts;if(Math.abs(dx)>40)open(cur+(dx<0?1:-1));ts=null});
}
var builder=document.getElementById('builder');
if(builder){
  var list=document.getElementById('picked'),btn=document.getElementById('sendReq');
  function sel(){return Array.prototype.map.call(builder.querySelectorAll('.circ[aria-pressed=true]'),function(c){return c.getAttribute('data-name')})}
  function refresh(){
    var s=sel();list.innerHTML='';
    if(!s.length){var li=document.createElement('li');li.className='empty';li.textContent='Flip on the circuits you need.';list.appendChild(li)}
    s.forEach(function(n){var li=document.createElement('li');li.textContent=n;list.appendChild(li)});
  }
  builder.querySelectorAll('.circ').forEach(function(c){c.addEventListener('click',function(){c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true');refresh()})});
  btn.addEventListener('click',function(e){
    e.preventDefault();
    var s=sel(),name=(document.getElementById('pbName')||{}).value||'',note=(document.getElementById('pbNote')||{}).value||'';
    var body='Hello Brittania Electric,\n\nI would like a free estimate for:\n'+(s.length?s.map(function(x){return '- '+x}).join('\n'):'- (please advise)')+'\n\nName: '+name+'\nDetails: '+note+'\n';
    window.location.href='mailto:info@brittaniaelectric.com?subject='+encodeURIComponent('Estimate request'+(s.length?': '+s.join(', '):''))+'&body='+encodeURIComponent(body);
  });
  refresh();
}
var cf=document.getElementById('cform');
if(cf){cf.addEventListener('submit',function(e){
  e.preventDefault();
  var g=function(id){var el=document.getElementById(id);return el?el.value:''};
  var body='Hello Brittania Electric,\n\nName: '+g('cfName')+'\nPhone: '+g('cfPhone')+'\nService: '+g('cfService')+'\n\n'+g('cfMsg')+'\n';
  window.location.href='mailto:info@brittaniaelectric.com?subject='+encodeURIComponent('Service request'+(g('cfService')?': '+g('cfService'):''))+'&body='+encodeURIComponent(body);
})}
var pv=document.getElementById('pv');
if(pv){try{if(sessionStorage.getItem('pvHide')==='1')pv.classList.add('hide')}catch(e){}
  pv.querySelector('button').addEventListener('click',function(){pv.classList.add('hide');try{sessionStorage.setItem('pvHide','1')}catch(e){}})}
onScroll();
})();
