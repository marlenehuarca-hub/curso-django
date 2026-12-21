const campo = document.querySelector("#precio");
const boton = document.querySelector("#calcular");
const resultado = document.querySelector("#resultado");

boton.addEventListener("click", function () {
    const precio = parseFloat(campo.value);

    const precioConIVA = precio * 1.04;

    resultado.textContent = "Precio con IVA: " + precioConIVA.toFixed(2) + " €";
});