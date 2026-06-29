const submit_button = document.getElementById("btnSubmit") as HTMLButtonElement;
const form = document.getElementById("userInput") as HTMLTextAreaElement;
const URL = "http://127.0.0.1:8000/user_input/";

submit_button.onclick = async (event: MouseEvent) => {
    console.log("Clicked!");
    console.log(event.target);

    if(form.value === ""){
        alert("Please fill the form.");
    }
    else {
        try{
            const result = await send_data(form.value);
            console.log(result);
        } catch (error) {
            console.error(error);
        }
        form.value = "";
        alert("Your message to the local council has been sent.")
    }   
}

async function send_data(userMessage: string){
    const response = await fetch(URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            message: userMessage,
        }),
    });
    if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`);
    }
    return response.json();
}