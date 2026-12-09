let heading = document.getElementById("heading")
let btn = document.getElementById("btn")

btn.addEventListener("click",headingFun)
function headingFun(){
    heading.style.backgroundColor="red"
    heading.innerHTML="DOM class"
    heading.style.color="green"
    heading.style.fontSize="100px"
}