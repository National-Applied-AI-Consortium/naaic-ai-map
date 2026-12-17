// Same stored theme as the map. Loaded in <head> so the page never flashes the wrong theme.
try{var t=localStorage.getItem("naaic-theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}
document.addEventListener("DOMContentLoaded",function(){
  var st=document.getElementById("copied"),post=document.getElementById("post");
  document.querySelectorAll("[data-copy]").forEach(function(b){
    b.hidden=false;
    b.addEventListener("click",function(){
      var link=b.dataset.copy==="link",text=link?document.querySelector('link[rel="canonical"]').href:post.value;
      navigator.clipboard.writeText(text).then(function(){st.textContent=link?"Link copied.":"Post text copied."},
        function(){post.focus();post.select();st.textContent="Copy failed: the post text is selected, press Ctrl+C or ⌘C."});
    });
  });
});
