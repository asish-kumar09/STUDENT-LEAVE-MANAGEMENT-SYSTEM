function approveLeave(id){
  document.getElementById("leave-id-"+id).value=id;
  document.getElementById("action-"+id).value="approve";
  document.getElementById("form-"+id).submit();
}
function rejectLeave(id){
  document.getElementById("leave-id-"+id).value=id;
  document.getElementById("action-"+id).value="reject";
  document.getElementById("form-"+id).submit();
}
