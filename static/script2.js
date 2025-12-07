document.addEventListener("DOMContentLoaded", function(){
  const forms=document.querySelectorAll("form");
  forms.forEach(f=>{
    f.addEventListener("submit", function(e){
      const pass=f.querySelector("input[name='password']");
      const confirm=f.querySelector("input[name='confirm_password']");
      if(confirm && pass && pass.value!==confirm.value){
        alert("Passwords do not match!");
        e.preventDefault();
      }
    });
  });
});
