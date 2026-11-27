/* LIVION 2 Android bridge: added only inside the APK. The game code itself is unchanged. */
(function(){
  window.LIVION_ANDROID = true;
  function vis(id){var e=document.getElementById(id);return !!(e&&!e.hidden&&!e.classList.contains('gone'));}
  function click(id){var e=document.getElementById(id);if(e)e.click();}
  var A = window.LivionAndroid = {};
  // Back button: close the full map / settings first; on the title screen leave the app; in game open settings.
  A.back = function(){
    try{
      if(vis('fmap')){click('fmx');return 'ok';}
      if(vis('panel')){click('closeP');return 'ok';}
      if(vis('start')) return 'exit';
      click('gear'); return 'ok';
    }catch(e){return 'ok';}
  };
  A.bg = function(){}; A.fg = function(){};
  var st=document.createElement('style');
  st.textContent='*{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}';
  document.head.appendChild(st);
  document.addEventListener('contextmenu',function(e){e.preventDefault();});
})();
