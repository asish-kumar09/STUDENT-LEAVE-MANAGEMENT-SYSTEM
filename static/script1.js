function filterHistory(status){
  const rows=document.querySelectorAll("table tr");
  rows.forEach((row,idx)=>{
    if(idx===0) return;
    const s=row.cells[3].innerText;
    row.style.display=(status==='All'||s===status)?"":"none";
  });
}
