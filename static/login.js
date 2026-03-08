const button = document.getElementById("button-click")
let input_user = document.getElementById("input-user")

let plus = document.getElementById("plus")   /*부르고 써야함.*/
    console.log(button) /*문제 없음*/   
    console.log(plus)  /*문제 없음*/ 



old_input = [];
button.addEventListener("click", 
    function(e)
    {
        if (input_user != "")
        { 
            
            let old_input = input_user
            console.log(old_input)
            plus.innerHTML = "<h1>"+old_input+"</h1>"
            console.log(e,"클릭함!")
        }

    }
)

/*이걸 왜 했는가?
받은걸 매번 추가하는
배열을 만들어서 추가하는 방식

*/