from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from sitio.forms import ConsultaForm
from sitio.models import CATEGORIAS, Consulta, Servicio

from .forms import ServicioForm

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


# ---------- CMS: Gestor de Contenidos (página Servicios) ----------

@login_required
def cms(request):
    servicios = Servicio.objects.all()
    return render(request, 'panel/cms.html', {'servicios': servicios})


@login_required
def servicio_crear(request):
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'El servicio fue creado. Ya se muestra en la página Servicios.')
            return redirect('cms')
    else:
        form = ServicioForm()

    return render(request, 'panel/servicio_form.html', {'form': form, 'titulo': 'Nuevo servicio'})


@login_required
def servicio_editar(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        form = ServicioForm(request.POST, instance=servicio)
        if form.is_valid():
            form.save()
            messages.success(request, 'El servicio fue actualizado. Los cambios ya se ven en la página Servicios.')
            return redirect('cms')
    else:
        form = ServicioForm(instance=servicio)

    return render(request, 'panel/servicio_form.html', {'form': form, 'titulo': 'Editar servicio'})


@login_required
def servicio_eliminar(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        servicio.delete()
        messages.success(request, 'El servicio fue eliminado.')
        return redirect('cms')

    return render(request, 'panel/confirmar_eliminar.html', {
        'objeto': servicio,
        'volver': 'cms',
    })
