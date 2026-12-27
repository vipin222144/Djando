from django.shortcuts import render, redirect, get_object_or_404
from .forms import SignupForm
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Subject,Order,OrderItem
from django_ratelimit.decorators import ratelimit
from django.db.models import Q

def index(request):
    return render(request,'box/home.html')

def signup_view(request):

    if request.method == 'POST':

        form = SignupForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration successful!"
            )

            return redirect('login')

    else:
        form = SignupForm()

    return render(
        request,
        'box/singup.html',
        {'form': form}
    )

#timeLimit
@ratelimit(
    key='ip',
    rate='2/5m',
    method='POST',
    block=True
              )
#login
def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')

        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'box/login.html')



@login_required(login_url='login')
def about(request):
    return render(request, 'box/about.html')

#@login_required(login_url='login')
'''
def home(request):
    search = request.GET.get('search', '').strip()

    if search:
        products = Subject.objects.filter( name__icontains=search )
    else:
       subject = Subject.objects.all()
       return render(request, 'box/base.html',{'subject':subject})
'''

def home(request):

    search = request.GET.get('search', '').strip()

    if search:
        subject = Subject.objects.filter(
            name__icontains=search
        )
    else:
        subject = Subject.objects.all()

    return render(request, 'box/base.html', {
        'subject': subject
    })
    
@login_required(login_url='login')
def contact(request):
    return render(request, 'box/contact.html')

   
# Search Home Page



    
#logout
def logout_view(request):

    logout(request)

    messages.success(request, "You have logged out successfully!")

    return redirect('login')


def subject(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        pdf = request.FILES.get('pdf')
        code = request.POST.get('code')
        title = request.POST.get('title')

        Subject.objects.create(
            name=name,
            pdf=pdf,
            code=code,
            title=title
        )

        return redirect('subject')

    subjects = Subject.objects.all()

    return render(request, 'box/subject.html', {
        'subjects': subjects
    })

def subdata(request):
    subjects = Subject.objects.all()
    return render(request,'box/subdata.html',{
        'subjects':subjects
    })


def add_to_cart(request, product_id):

    subject = get_object_or_404(Subject, id=product_id)

    cart = request.session.get('cart', {})

    product_id = str(subject.id)

    cart[product_id] = cart.get(product_id, 0) + 1

    request.session['cart'] = cart

    return redirect('home')

def view_cart(request):

    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():

        product = get_object_or_404(Subject, id=product_id)

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'box/cart.html', {
        'cart_items': cart_items,
        'total': total
    })

# Remove Product
def remove_from_cart(request, product_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})
        product_id = str(product_id)

        if product_id in cart:
            del cart[product_id]

        request.session['cart'] = cart

    return redirect('view_cart')

# Increase Quantity
def increase_quantity(request, product_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})
        product_id = str(product_id)

        if product_id in cart:
            cart[product_id] += 1

        request.session['cart'] = cart

    return redirect('view_cart')


# Decrease Quantity
def decrease_quantity(request, product_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})
        product_id = str(product_id)

        if product_id in cart:
            cart[product_id] -= 1

            # Quantity zero होने पर Product Remove
            if cart[product_id] <= 0:
                del cart[product_id]

        request.session['cart'] = cart

    return redirect('view_cart')



def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Subject, id=product_id)
        subtotal = product.price * quantity

        products.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

        total += subtotal

    if request.method == 'POST':
        order = Order.objects.create(
            customer_name=request.POST.get('customer_name'),
            mobile=request.POST.get('mobile'),
            email=request.POST.get('email'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            pincode=request.POST.get('pincode'),
            payment_method=request.POST.get('payment_method'),
            total_amount=total
        )
        for item in products:
            OrderItem.objects.create(
                order=order,
                subject=item['product'],
                quantity=item['quantity'],
                price=item['product'].price
            )

        request.session['cart'] = {}
        request.session.modified = True

        return redirect('order_success', order_id=order.id)

    return render(request, 'box/checkout.html', {
        'products': products,
        'total': total
    })


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    return render(request, 'box/order_success.html', {
        'order': order
    })


def order_now(request, product_id):

    product = get_object_or_404(Subject, id=product_id)

    # Selected product को cart में डालना
    request.session['cart'] = {
        str(product.id): 1
    }

    request.session.modified = True


    return redirect('checkout')

