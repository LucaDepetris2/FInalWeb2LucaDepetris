from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from sitio.forms import ConsultaForm
from sitio.models import CATEGORIAS, Consulta

# Todas las vistas del panel llevan @login_required:
# si no hay sesión iniciada, Django redirige al inicio de sesión (LOGIN_URL).


# ---------- Dashboard: Gestor de Consultas ----------

@login_required
def dashboard(request):
    consultas = Consulta.objects.all()

    # Resumen estadístico: total y cantidad por cada categoría
    por_categoria = []
    for valor, nombre in CATEGORIAS:
        por_categoria.append({
            'nombre': nombre,
            'cantidad': consultas.filter(categoria=valor).count(),
        })

    contexto = {
        'consultas': consultas,
        'total': consultas.count(),
        'por_categoria': por_categoria,
    }
    return render(request, 'panel/dashboard.html', contexto)


@login_required
def consulta_detalle(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    return render(request, 'panel/consulta_detalle.html', {'consulta': consulta})


@login_required
def consulta_crear(request):
    if request.method == 'POST':
        form = ConsultaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La consulta fue creada correctamente.')
            return redirect('dashboard')
    else:
        form = ConsultaForm()

    return render(request, 'panel/consulta_form.html', {'form': form, 'titulo': 'Nueva consulta'})


@login_required
def consulta_editar(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = ConsultaForm(request.POST, instance=consulta)
        if form.is_valid():
            form.save()  # al guardar se vuelve a clasificar
            messages.success(request, 'La consulta fue actualizada correctamente.')
            return redirect('dashboard')
    else:
        form = ConsultaForm(instance=consulta)

    return render(request, 'panel/consulta_form.html', {'form': form, 'titulo': 'Editar consulta'})


@login_required
def consulta_eliminar(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        consulta.delete()
        messages.success(request, 'La consulta fue eliminada.')
        return redirect('dashboard')

    return render(request, 'panel/confirmar_eliminar.html', {
        'objeto': consulta,
        'volver': 'dashboard',
    })
