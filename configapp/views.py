from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.messages import success
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.template.context_processors import request
from django.contrib.auth import authenticate, login
from configapp.forms import *
from django.contrib.auth import logout
from .models import *
from django.contrib.auth.models import User

def logoutUser(request):
    logout(request)
    messages.info(request, 'Tizimdan chiqdingiz.')
    return redirect('index')

def index(request):
    cat = Category.objects.all()
    pro = Product.objects.all()
    content = {
        'cat':cat,
        'pro':pro
    }
    return render(request,'index.html',content)


def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                messages.success(request, 'Admin sifatida tizimga kirdingiz!')
                return redirect('adminUser')
            else:
                messages.success(request, 'Xush kelibsiz!')
                return redirect('userPage')
        else:
            messages.error(request, 'Username yoki parol xato!')

    form = UserLoginForm()
    return render(request, 'loginpage.html', {'form': form})


# =============================================================
def adminUserPage(request):
    return render(request, 'adminpage.html')




def userPage(request):
    pro = Product.objects.all()
    user_cart = None
    if request.user.is_authenticated:
        user_cart = Cart.objects.filter(user=request.user, purchased=False)
    return render(request, 'userpage.html', {'pro': pro, 'user_cart': user_cart})


# user korzinkasi  view



def user_cart(request):
    if not request.user.is_authenticated:
        return redirect('loginPage')

    cart_items = Cart.objects.filter(user=request.user, purchased=False)

    for item in cart_items:
        # price ni float ga o'girib, jami narxni hisoblash
        item.total_price = float(item.product.price) * item.quantity

    total_quantity = sum(item.quantity for item in cart_items)
    total_price = sum(item.total_price for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total_quantity': total_quantity,
        'total_price': total_price
    }
    return render(request, 'user-cart.html', context)


def add_to_cart(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    product = get_object_or_404(Product, pk=pk)
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        purchased=False
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


def remove_from_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, pk=cart_id, user=request.user)
    cart_item.delete()
    return redirect('cart')

def increase_quantity(request, pk):
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart')


def decrease_quantity(request, pk):
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()  # miqdor 1 bo'lsa, tugmani bosganda item o'chadi
    return redirect('cart')





def add_to_cart(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')  # Login bo'lmasa redirect

    product = get_object_or_404(Product, pk=pk)

    # Cart modeliga moslab
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        purchased=False  # hali sotib olinmagan mahsulot
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')







def adminproduct(request):
    pro = Product.objects.all()
    cat = Category.objects.all()
    return render(request, 'products.html', {'pro': pro,'cat':cat})


# admin paneldagi delete product
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, 'Product muvaffaqiyatli o‘chirildi!')
    return redirect('product')

# admin paneldagi ochirish categorylarni
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    messages.success(request, 'Category muvaffaqiyatli o‘chirildi!')
    return redirect('product')


# admin panelda product qo'shish
def addproduct(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product')

    else:
        form = ProductForm()

    return render(request, 'add-product.html', {'form': form})

# admin panleda category qosish
def addcategory(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product')

    else:
        form = CategoryForm()

    return render(request, 'add-category.html',{'form':form})



def update_product(request, pk):
    new  = Product.objects.get(pk=pk)  # pk orqali productni olish
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=new)  # POST va FILES bilan form
        if form.is_valid():
            form.save()  # ma'lumotlarni yangilash
            return redirect('product')  # update tugagach redirect
    else:
        form = ProductForm(instance=new)  # formni oldingi ma'lumotlar bilan to‘ldirish

    return render(request,"update-product.html",{'form':form, 'new':new})


# def admin_userlist(request):
#     if not request.user.is_superuser:
#         return redirect('index')
#
#     users = User.objects.all()
#     return render(request,'admin-user-list.html',{'users':users})

# def admin_userlist(request):
#     if not request.user.is_superuser:
#         return redirect('index')
#
#     users = User.objects.all()  # hamma userlarni oladi
#     return render(request,'admin-user-list.html',{'users':users})
#



# def admin_userlist(request):
#     if not request.user.is_superuser:
#         return redirect('index')  # Agar admin bo‘lmasa, boshqa sahifaga yuboradi
#
#     users = User.objects.filter(is_superuser=False)
#     return render(request, 'admin-user-list.html', {'users': users})
