// Sends the guide email forms without leaving the page. Loaded after every form, set up once.
if(!window.nsMail){window.nsMail=1;
document.addEventListener('submit',function(e){
  var f=e.target; if(!f.matches('.g-mail'))return; e.preventDefault();
  var note=f.querySelector('[role=status]'), b=f.querySelector('button'), m=f.elements.EMAIL;
  if(!m.value.trim()||!m.checkValidity()){note.textContent='Please check your email address.';m.focus();return;}
  if(!f.getAttribute('action')){note.textContent='This form isn’t connected yet.';return;}
  f.elements.CARDS.value=window.nsCardsCode?window.nsCardsCode():'';
  // Brevo's form takes at most 500 characters here; a longer code would not reach the email whole.
  if(f.elements.CARDS.value.length>500){note.textContent='Your card changes are too long to email. Remove a job you added, then try again.';return;}
  b.disabled=true; note.textContent='Sending…';
  fetch(f.action+'?isAjax=1',{method:'POST',body:new FormData(f)}).then(function(r){return r.json();}).then(function(d){
    if(d.success){note.textContent=f.dataset.ok||('Sent to '+m.value.trim()+'. If it isn’t there in a few minutes, check your spam folder.');m.value='';}
    else note.textContent=(d.errors&&d.errors.EMAIL)||d.message||'That didn’t go through. Please try again.';
  }).catch(function(){note.textContent='That didn’t go through. Please try again.';}).then(function(){b.disabled=false;});
});
}
