const container = document.getElementById("cards-container");

fetch("https://официальный-домен-пользователей.com/api/users")
    .then(res => res.json())
    .then(data => {
        data.slice(0, 6).forEach(user => {
            const card = document.createElement("div");
            card.classList.add("card");

            card.innerHTML = `
                <h3>${user.name}</h3>
                <p>Email: ${user.email}</p>
                <p>Город: ${user.address.city}</p>
            `;

            container.appendChild(card);
        });
    })
    .catch(err => console.log(err));