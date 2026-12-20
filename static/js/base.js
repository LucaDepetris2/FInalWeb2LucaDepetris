// Script general del sitio: cierra automáticamente las alertas después de 6 segundos.
document.addEventListener('DOMContentLoaded', function () {
    const alertas = document.querySelectorAll('.alert-lumen');

    alertas.forEach(function (alerta) {
        setTimeout(function () {
            bootstrap.Alert.getOrCreateInstance(alerta).close();
        }, 6000);
    });
});
