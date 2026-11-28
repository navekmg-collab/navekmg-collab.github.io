(function(){if(matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver'in window))return;
document.documentElement.classList.add('js');
var els=document.querySelectorAll('.card,.step,.chips a,blockquote,details,.ticks li,h2');
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var t=x.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){t.style.transitionDelay=''},900)}})},{threshold:.15});
els.forEach(function(el,i){el.classList.add('rv');el.style.transitionDelay=(i%4)*80+'ms';io.observe(el)});
document.querySelectorAll('.card').forEach(function(c){
 c.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
  c.style.setProperty('--mx',(x+.5)*r.width+'px');c.style.setProperty('--my',(y+.5)*r.height+'px');c.style.setProperty('--ry',(-x*12)+'deg');c.style.setProperty('--rx',(y*12)+'deg')});
 c.addEventListener('pointerleave',function(){c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')})});
})();
