import datetime
from django.shortcuts import get_object_or_404, render, redirect
from .forms import ContactoForm, RegistroForm
from .models import Contacto
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
# Create your views here.

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape


@login_required
def create_contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contacto_list')
    else:
        form = ContactoForm()
    return render(request, 'contacto/contacto_form.html', {'form':form})

def contacto_list(request):
    query = request.GET.get("q")
    if query:
        contactos = Contacto.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )
    else:
        contactos = Contacto.objects.all()
    return render(request, 'contacto/contacto_list.html', {'contactos': contactos})

@login_required
def delete_contacto(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method == 'POST':
        contacto.delete()
        return redirect('contacto_list')
    return render(request, 'contacto/contacto_confirm_delete.html', {'contacto': contacto})

@login_required
def update_contacto(request,pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method=='POST':
        form = ContactoForm(request.POST, instance=contacto)
        if form.is_valid():
            form.save()
            return redirect('contacto_list')
    else:
        form = ContactoForm(instance = contacto)
    return render(request,'contacto/contacto_form.html',{'form':form, 'contacto':contacto})

def generar_pdf_contacto(request):
    response = HttpResponse(content_type = 'application/pdf')
    response['Content-Disposition'] = 'inline; filename="contacto.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle ("Reporte de Contacto")

    width, height = letter
    pdf.setFont("Helvetica-Bold", 16)
    texto = "Lista de Contactos"
    pdf.drawString(100, height-40, texto)

    # Encabezados de la tabla
    encabezados = ["Nombre", "Apellido", "Fecha de nac."]
    x_inicial = 100
    y = height - 80
    pdf.setFont("Helvetica-Bold", 12)
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial + i * 150, y, encabezado)

    y -= 10
    pdf.line(100, y, width-100, y)

    y -= 20
    query = request.GET.get("q")
    if query:
        contactos = Contacto.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )
    else:
        contactos = Contacto.objects.all()
    pdf.setFont("Helvetica-Bold", 12)
    for contacto in contactos:
        pdf.drawString(100, y, contacto.nombre)
        pdf.drawString(250, y, contacto.apellidos)
        pdf.drawString(400, y, contacto.fecha_nac.strftime("%d-%m-%y"))

        y -= 15

    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30,20, f"Fecha de generacion: {fecha_generacion}")

    pdf.showPage()
    pdf.save()
    return response

def logout_view(request):
    logout(request)
    return redirect('login')

def index (request):
    return render (request, "contacto/index.html")

def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})