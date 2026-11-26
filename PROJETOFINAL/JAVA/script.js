
const temaSalvo = localStorage.getItem("tema");

if (temaSalvo === "escuro") {
    document.body.classList.add("tema-escuro");
}

const botaoTema = document.getElementById("botaoTema");

if (botaoTema) {
    botaoTema.textContent = document.body.classList.contains("tema-escuro")
        ? "Mudar para tema claro"
        : "Mudar para tema escuro";

    botaoTema.addEventListener("click", function () {
        document.body.classList.toggle("tema-escuro");

        if (document.body.classList.contains("tema-escuro")) {
            localStorage.setItem("tema", "escuro");
            botaoTema.textContent = "Mudar para tema claro";
        } else {
            localStorage.setItem("tema", "claro");
            botaoTema.textContent = "Mudar para tema escuro";
        }
    });
}
