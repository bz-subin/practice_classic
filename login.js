const button = document.getElementsByClassName("button-click")    
let plus = document.getElementsByClassName("plus")   /*부르고 써야함.*/

button.addEventListener("click", 
    function(e){
        plus.innerHTML = "<h1>hello</h1>"
        console.log(e,"클릭함!")
})
/*e가 자꾸 not defined 뜸_정의 문제*/