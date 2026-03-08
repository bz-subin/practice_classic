const button = document.getElementById("button-click")
let plus = document.getElementById("plus")   /*부르고 써야함.*/
    console.log(button) /*문제 없음*/   
    console.log(plus)  /*문제 없음*/ 

button.addEventListener("click", 
    function(e){
        plus.innerHTML = "<h1>hello</h1>"
        console.log(e,"클릭함!")
})

/*e가 자꾸 not defined 뜸_정의 문제 -> 함수 없어서 생겼던 문제*/
/*not a function -> console log로 확인 해보기로 함 -> class를 id로 수정하니까 잘 돌아감*/