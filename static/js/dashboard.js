const btn = document.getElementById("themeToggle");

btn.addEventListener("click", function(){

    document.body.classList.toggle("dark");

    if(document.body.classList.contains("dark")){
        btn.innerHTML="☀️";
    }else{
        btn.innerHTML="🌙";
    }

});