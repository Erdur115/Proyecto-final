document.addEventListener('DOMContentLoaded', () => {
    const formulario = document.querySelector('form');
    const inputFecha = document.querySelector('input[name="fecha"]');

    // 1. Evitar que el usuario seleccione fechas anteriores a hoy
    if (inputFecha) {
        const hoy = new Date().toISOString().split('T')[0];
        inputFecha.setAttribute('min', hoy);
    }

    // 2. Validar antes de enviar a Flask
    if (formulario) {
        formulario.addEventListener('submit', (evento) => {
            const cantidad = document.querySelector('input[name="cantidad"]').value;
            
            if (cantidad <= 0) {
                evento.preventDefault(); // Detiene el envío solo si hay error
                alert('La cantidad de personas debe ser al menos 1.');
            }
        });
    }
});
