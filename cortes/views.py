from django.shortcuts import render

def inicio (request):
    return render (request, "cortes/inicio.html")
def registro(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellidop = request.POST.get('apellidop')
        apellidom = request.POST.get('apellidom')
        edad = request.POST.get('edad')
        genero = request.POST.get('genero')
        intereses = request.POST.get('intereses')

        print('tus datos registrados son:')
        print('nombre: ', nombre)
        print('apellido paterno:' , apellidop)
        print('apellido materno: ' , apellidom)
        print('edad: ' , edad)
        print('genero: ' , genero)
        print('intereses: ' , intereses)
    return render (request, "cortes/formregistro.html")
def futbol(request):
    return render (request, "cortes/futbol.html")
