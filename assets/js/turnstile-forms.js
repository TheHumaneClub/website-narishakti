// Adds Cloudflare Turnstile to the sign-up forms. Brevo checks the answer with the secret key held there;
// the widget puts it in a hidden field named cf-turnstile-response, which is sent with the form.
if(!window.nsTurnstile){window.nsTurnstile=1;(function(){
  var KEY='0x4AAAAAAHG_lgunZCs5BI50';
  // Cloudflare's always-pass test key, so the forms can be tried on a local preview.
  if(location.hostname==='localhost'||location.hostname==='127.0.0.1')KEY='1x00000000000000000000AA';
  var ids=new Map();
  window.nsTurnstileReady=function(){
    document.querySelectorAll('form.g-mail, form#hp-signup').forEach(function(f){
      var box=document.createElement('div'); box.className='ts-box';
      var note=f.querySelector('[role=status]'); note.parentNode.insertBefore(box,note);
      ids.set(f,window.turnstile.render(box,{sitekey:KEY,appearance:'interaction-only',
        action:f.id==='hp-signup'?'updates':f.elements.SCIENCE_GUIDE?'science':'downloads'}));
    });
  };
  // Runs before the forms' own handlers: hold the sign-up until the check has an answer.
  document.addEventListener('submit',function(e){
    var f=e.target; if(!f.matches('form.g-mail, form#hp-signup'))return;
    var answer=f.elements['cf-turnstile-response'];
    if(!answer||!answer.value){
      e.preventDefault(); e.stopPropagation();
      f.querySelector('[role=status]').textContent='Checking you’re not a robot. Try again in a moment. If this keeps showing, reload the page.';
      return;
    }
    // Each answer works once, so get a new one after this send has read the form.
    setTimeout(function(){window.turnstile.reset(ids.get(f));},0);
  },true);
  var s=document.createElement('script');
  s.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=nsTurnstileReady'; s.async=true;
  document.head.appendChild(s);
})();}
