(function(){
  var d=document, root=d.documentElement; root.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Sticky header state
  var header=d.querySelector('.site-header');
  function onScroll(){header&&header.classList.toggle('scrolled',window.scrollY>12)}
  onScroll(); window.addEventListener('scroll',onScroll,{passive:true});

  // Mobile menu
  var btn=d.querySelector('.menu-btn'), nav=d.getElementById('site-nav');
  if(btn&&nav){
    btn.addEventListener('click',function(){
      var open=nav.classList.toggle('open'); btn.setAttribute('aria-expanded',open);
    });
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');btn.setAttribute('aria-expanded','false');btn.focus()}});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A'){nav.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
  }

  // Reveal on scroll
  var items=[].slice.call(d.querySelectorAll('.reveal'));
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    items.forEach(function(el){io.observe(el)});
  } else items.forEach(function(el){el.classList.add('in')});

  // Hero parallax (pointer), skipped for reduced motion
  var art=d.querySelector('.hero-art');
  if(art&&!reduce&&window.matchMedia('(pointer:fine)').matches){
    var layers=art.querySelectorAll('[data-depth]');
    d.querySelector('.hero').addEventListener('pointermove',function(e){
      var r=art.getBoundingClientRect(), x=(e.clientX-r.left)/r.width-.5, y=(e.clientY-r.top)/r.height-.5;
      layers.forEach(function(l){var k=+l.dataset.depth;l.style.transform='translate('+(x*k)+'px,'+(y*k)+'px)'});
    });
  }

  // Website previews: local screenshot -> live screenshot service -> styled fallback
  d.querySelectorAll('img[data-site]').forEach(function(img){
    var step=0, site=img.dataset.site, local=img.dataset.local;
    var live='https://s0.wp.com/mshots/v1/'+encodeURIComponent(site)+'?w=1280&h=900';
    img.addEventListener('error',function(){
      step++;
      if(step===1){img.src=live}
      else{img.closest('.shot').classList.add('failed');img.style.display='none'}
    });
    img.src=local;
  });

  // Contact form (no backend: opens the visitor's email client)
  var form=d.getElementById('contact-form');
  if(form){
    var status=d.getElementById('form-status'), TO='Operations@vectorsol.in';
    var emailRe=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    function check(f){
      var input=f.querySelector('input,select,textarea'), v=input.value.trim(), ok=true;
      if(input.required&&!v) ok=false;
      if(ok&&input.type==='email'&&!emailRe.test(v)) ok=false;
      f.classList.toggle('invalid',!ok); input.setAttribute('aria-invalid',!ok); return ok;
    }
    form.querySelectorAll('.field').forEach(function(f){
      f.querySelector('input,select,textarea').addEventListener('blur',function(){check(f)});
      f.querySelector('input,select,textarea').addEventListener('input',function(){if(f.classList.contains('invalid'))check(f)});
    });
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var bad=null; form.querySelectorAll('.field').forEach(function(f){if(!check(f)&&!bad)bad=f});
      status.className='status';
      if(bad){
        status.textContent='Please fix the highlighted fields and try again.';
        status.classList.add('show','bad'); bad.querySelector('input,select,textarea').focus(); return;
      }
      var g=function(n){return form.elements[n].value.trim()};
      var body='Name: '+g('name')+'\nBusiness email: '+g('email')+'\nCompany: '+g('company')+'\nService required: '+g('service')+'\n\nProject description:\n'+g('message');
      var href='mailto:'+TO+'?subject='+encodeURIComponent('Project enquiry: '+g('service')+' — '+g('company'))+'&body='+encodeURIComponent(body);
      status.textContent='Thanks. Your email app should now open with your message prefilled. Nothing is sent until you press Send there. If it did not open, email '+TO+' directly.';
      status.classList.add('show','ok');
      window.location.href=href;
    });
  }
})();
