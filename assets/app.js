var f=document.getElementById('lead');
if(f){f.addEventListener('submit',function(ev){ev.preventDefault();var d=new FormData(f);
var t='היי, אני מתעניין/ת ביום הולדת.\nשם: '+d.get('n')+'\nתאריך: '+d.get('d')+'\nגיל החוגג/ת: '+d.get('a')+'\nמספר ילדים: '+(d.get('k')||'לא צוין')+'\nאזור: '+d.get('r');
window.open('https://wa.me/972524216936?text='+encodeURIComponent(t),'_blank');});}
