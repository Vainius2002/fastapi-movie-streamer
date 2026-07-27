const form = document.getElementById("loginForm");
const msg = document.getElementById("msg");

form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(form);
    const res = await fetch("/login", {method:"POST", body:formData});

    const data = await res.json();

    if (res.ok) {
        localStorage.setItem("token", data.access_token);
        msg.textContent = "Logged in successfully!";
        setTimeout(function () {
            window.location.href="/movies";
        }, 1000);
    } 
    else {
        setTimeout(function () {
            msg.textContent = `Failed to login: ${data.detail}`;
        }, 1000);
    }

});