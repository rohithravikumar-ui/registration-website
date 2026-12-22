document.getElementById("registrationForm")
.addEventListener("submit", async function(e) {

    e.preventDefault();

    const formData = new FormData(this);

    const password = formData.get("password");
    const confirmPassword = formData.get("confirm_password");

    if (password !== confirmPassword) {
        alert("Passwords do not match!");
        return;
    }

    const data = {
        first_name: formData.get("first_name"),
        last_name: formData.get("last_name"),
        email: formData.get("email"),
        password: password,
        contact: formData.get("contact"),
        gender: formData.get("gender")
    };

    try {
        const response = await fetch(
            "https://registration-website-nxs5.onrender.com/register",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Registration failed");
        }

        alert(result.message);
        this.reset();

    } catch (error) {
        alert(error.message);
    }

});
