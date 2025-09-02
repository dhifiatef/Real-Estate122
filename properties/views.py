from django.shortcuts import render, redirect
from .forms import PropertyForm
from .models import Property
def home(request):
    return render(request, 'home.html')
def property_list(request):
    props = Property.objects.all()
    ranked = sorted(props, key=lambda p: (p.offered_price / (p.calculate_base_price() or 1)))
    return render(request, 'properties/list.html', {'properties': ranked})
def property_create(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            form.save()
            if request.POST.get('save_and_add_another'):
                return redirect('property_create')
            return redirect('property_list')
    else:
        form = PropertyForm()
    return render(request, 'properties/form.html', {'form': form})
