from django.shortcuts import render,redirect
from.models import Food,Order,OrderItem
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm
from .models import Food, Category

def home(request):
    category_id = request.GET.get('category')

    if category_id:
        foods = Food.objects.filter(category_id=category_id)
    else:
        foods = Food.objects.all()

    categories = Category.objects.all()

    return render(request, 'index.html', {
        'foods': foods,
        'categories': categories
    })
def add_to_cart(request,food_id):
    print("ADD TO CART CLICKED",food_id)
    cart=request.session.get('cart',{})
    if str(food_id)in cart:
        cart[str(food_id)]+=1
    else:
        cart[str(food_id)]=1
    request.session['cart']=cart
    return redirect('home') 
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for food_id, quantity in cart.items():
        food = Food.objects.get(id=food_id)
        subtotal = food.price * quantity
        total += subtotal

        cart_items.append({
            'food': food,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })
def remove_from_cart(request, food_id):
    cart = request.session.get('cart', {})

    if str(food_id) in cart:
        del cart[str(food_id)]

    request.session['cart'] = cart

    return redirect('cart')
def increase_quantity(request, food_id):
    cart = request.session.get('cart', {})

    if str(food_id) in cart:
        cart[str(food_id)] += 1

    request.session['cart'] = cart
    return redirect('cart')
def decrease_quantity(request, food_id):
    cart = request.session.get('cart', {})

    if str(food_id) in cart:
        cart[str(food_id)] -= 1

        if cart[str(food_id)] <= 0:
            del cart[str(food_id)]

    request.session['cart'] = cart
    return redirect('cart')
def checkout(request):

    if request.method == "POST":

        name = request.POST['name']
        phone = request.POST['phone']
        address = request.POST['address']

        cart = request.session.get('cart', {})
        total = 0
        order=Order.objects.create(
            customer_name=name,
            phone=phone,
            address=address,
            total_amount=total
        )
        for food_id, quantity in cart.items():
            food = Food.objects.get(id=food_id)
            total+=food.price*quantity
            OrderItem.objects.create(
                order=order,
                food=food,
                quantity=quantity
            )

        order.total_amount=total
        order.save()
        request.session['cart'] = {}

        return render(request, 'success.html',{'order':order})

    return render(request, 'checkout.html')
def order_history(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request,'order_history.html',{'orders': orders}
    )
def register(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)

        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('home')
        
    else:
            form=UserCreationForm()
        
    return render(request,'register.html',{'form':form})
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})
def user_logout(request):
    logout(request)
    return redirect('home')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')

