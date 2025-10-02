from django.shortcuts import render, redirect, get_object_or_404
from .models import Solicitud 
from .forms import SolicitudForm 
from django.urls import reverse 


# LIST: mostrar todas las solicitudes 
def solicitud_list(request):     
    solicitudes = Solicitud.objects.order_by('-created_at')     
    return render(request, 'solicitudes/list.html', {'solicitudes': solicitudes})  

# DETAIL: ver una solicitud concreta 
def solicitud_detail(request, pk):     
    solicitud = get_object_or_404(Solicitud, pk=pk)     
    return render(request, 'solicitudes/detail.html', {'solicitud': solicitud})  

# CREATE: formulario para nueva solicitud 
def solicitud_create(request):
    if request.method == 'POST':         
        form = SolicitudForm(request.POST, request.FILES)         
        if form.is_valid():             form.save()             
        return redirect('solicitud_list')     
    else:         form = SolicitudForm()     
    return render(request, 'solicitudes/form.html', {'form': form, 'accion': 'Crear'})

# UPDATE: editar solicitud existente 
def solicitud_update(request, pk):     
    solicitud = get_object_or_404(Solicitud, pk=pk)     
    if request.method == 'POST':         
        form = SolicitudForm(request.POST, request.FILES, instance=solicitud)         
        if form.is_valid():             form.save()            
        return redirect('solicitud_detail', pk=pk)     
    else:         form = SolicitudForm(instance=solicitud)     
    return render(request, 'solicitudes/form.html', {'form': form, 'accion': 'Editar'})

# DELETE: confirmar y eliminar 
def solicitud_delete(request, pk):     
    solicitud = get_object_or_404(Solicitud, pk=pk)     
    if request.method == 'POST':         
        solicitud.delete()         
        return redirect('solicitud_list')     
    return render(request, 'solicitudes/confirm_delete.html', {'solicitud': solicitud})
#class crearMODEL_NAMECreateView(CreateView):
    model = Solicitud
    template_name = "form.html"

#por cada funcion hacer una vista generica, por cada vista generar un template que haga lo mismo "create.view list.view, update.view, delete.view" 
