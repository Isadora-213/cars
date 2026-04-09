from django . shortcuts import redirect , render
from cars . models import Car

# Create your views here .

def cars_view( request):
    search = request.GET.get('search')
    if search :
        cars = Car.objects.filter(model__contains= search).order_by('model')
    else:
        cars = Car.objects.all().order_by('model')
    """
    filtro na chave estrangeira
    cars = Car. objects. filter ( brand =1)
    cars = Car. objects. filter ( brand__name= ’ Fiat ’)
    cars = Car. objects. filter ( model__contains= ’o ’)
    icontains - ignora uppercase e lowercase
    order_by se colocar o - na frente do campo , faz decrescente
    """
    return render (request, 'cars . html', {'cars': cars })