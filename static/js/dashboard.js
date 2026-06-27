// Card Animation

const cards=document.querySelectorAll(".card");

cards.forEach((card,index)=>{

card.style.opacity=0;

card.style.transform="translateY(40px)";

setTimeout(()=>{

card.style.transition=".7s";

card.style.opacity=1;

card.style.transform="translateY(0px)";

},index*120);

});


// Progress Animation

const progress=document.querySelector(".progress-bar");

if(progress){

const width=progress.style.width;

progress.style.width="0%";

setTimeout(()=>{

progress.style.transition="2s";

progress.style.width=width;

},400);

}