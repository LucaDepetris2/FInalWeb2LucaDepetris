// Validación del formulario de contacto antes de enviarlo al servidor.
document.addEventListener('DOMContentLoaded', function () {
    const formulario = document.getElementById('form-contacto');

    // Marca un campo como inválido y muestra el mensaje debajo
    function mostrarError(campo, mensaje) {
        campo.classList.add('is-invalid');
        document.getElementById('error-' + campo.name).textContent = mensaje;
    }

    formulario.addEventListener('submit', function (evento) {
        const nombre = formulario.nombre;
        const email = formulario.email;
        const telefono = formulario.telefono;
        const mensaje = formulario.mensaje;
        let valido = true;

        // Limpia los errores anteriores
        formulario.querySelectorAll('.is-invalid').forEach(function (campo) {
            campo.classList.remove('is-invalid');
        });

        if (nombre.value.trim().length < 3) {
            mostrarError(nombre, 'Ingresá tu nombre y apellido.');
            valido = false;
        }

        const formatoEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!formatoEmail.test(email.value.trim())) {
            mostrarError(email, 'Ingresá un correo electrónico válido.');
            valido = false;
        }

        const formatoTelefono = /^[0-9+\-\s]*$/;
        if (!formatoTelefono.test(telefono.value)) {
            mostrarError(telefono, 'El teléfono solo puede contener números, espacios, guiones y +.');
            valido = false;
        }

        if (mensaje.value.trim().length < 10) {
            mostrarError(mensaje, 'El mensaje debe tener al menos 10 caracteres.');
            valido = false;
        }

        // Si algo falla, no se envía el formulario
        if (!valido) {
            evento.preventDefault();
        }
    });
});
