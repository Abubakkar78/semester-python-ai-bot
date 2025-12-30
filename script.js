async function send(){
 let i=document.getElementById("input");
 let msg=i.value;
 if(!msg) return;

 chat.innerHTML+=`<div class="user">🧑 ${msg}</div>`;

 let res=await fetch("/ask",{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({message:msg})
 });

 let data=await res.json();
 chat.innerHTML+=`<div class="bot">🤖 ${data.answer}</div>`;
 i.value="";
 chat.scrollTop=chat.scrollHeight;
}
