// Filtro de la galería del portfolio por categoría.
// Cada botón tiene data-categoria y cada foto también; se ocultan las que no coinciden.
document.addEventListener('DOMContentLoaded', function () {
    const botones = document.querySelectorAll('.filtro');
    const fotos = document.querySelectorAll('.galeria-item');

    botones.forEach(function (boton) {
        boton.addEventListener('click', function () {
            const categoria = boton.dataset.categoria;

            // Marca el botón elegido
            botones.forEach(function (b) { b.classList.remove('activo'); });
            boton.classList.add('activo');

            // Muestra u oculta cada foto
            fotos.forEach(function (foto) {
                if (categoria === 'todas' || foto.dataset.categoria === categoria) {
                    foto.style.display = 'block';
                } else {
                    foto.style.display = 'none';
                }
            });
        });
    });
});
