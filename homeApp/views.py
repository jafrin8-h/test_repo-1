from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import Http404
from productApp.models import product_table, category_table

# Create your views here.

def index(request):
    print('home page')
    all_product=product_table.objects.all()
    print(all_product)
    context={'all_product':all_product}
    return render(request,"index.html",context)

def help_func(request):
    return render (request,"help_func.html")

def support_func(request):
    return render (request, "support_func.html")

def contact_us_func(request):
    return render (request , "contact_us_func.html")

def shop_func(request):
    return render ( request , "shop_func.html")

def product_details_func(request, product_id=None):
    if product_id:
        try:
            product = product_table.objects.get(id=product_id)
            context = {'product': product}
            return render(request, "product_details_func.html", context)
        except product_table.DoesNotExist:
            raise Http404("Product not found in database")
    else:
        # Handle case when no product_id is provided
        all_products = product_table.objects.all()
        context = {'all_products': all_products}
        return render(request, "product_details_func.html", context)

def best_seller_func(request):
    # For now, get all products (in a real app, you'd filter by weekly sales)
    best_sellers = product_table.objects.filter(is_active=True).order_by('-stock')[:8]
    context = {'best_sellers': best_sellers}
    return render(request, "best_seller_func.html", context)

def cart_func(request):
    return render (request , "cart_func.html")

def checkout_func(request):
    return render (request , "checkout_func.html")

def custom_404_view(request, exception):
    """
    Custom 404 view for product not found errors
    """
    return render(request, '404.html', status=404)

def forget_password_func(request):
    """
    Handle forget password requests
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        
        # Basic validation
        if email:
            # In a real application, you would:
            # 1. Check if email exists in database
            # 2. Generate password reset token
            # 3. Send email with reset link
            # 4. Show success message
            
            messages.success(request, f'Password reset instructions have been sent to {email}. Please check your email.')
            return redirect('login_func')
        else:
            messages.error(request, 'Please enter a valid email address.')
    
    return render(request, 'forget_password.html')

def add_product_func(request):
    if not request.user.is_staff:
        messages.error(request, "You don't have permission to add products!")
        return redirect('index')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        old_price = request.POST.get('old_price')
        choose_category = request.POST.get('choose_category')
        image = request.FILES.get('image')
        
        try:
            # Get or create category
            category, created = category_table.objects.get_or_create(title=choose_category)
            
            # Get or create a default brand
            from productApp.models import brand_table
            brand, brand_created = brand_table.objects.get_or_create(
                title="Default Brand",
                defaults={'description': 'Default brand for products'}
            )
            
            # Create slug from name
            import re
            slug = re.sub(r'[^a-zA-Z0-9\s]', '', name).lower().replace(' ', '-')
            
            # Ensure slug is unique
            original_slug = slug
            counter = 1
            while product_table.objects.filter(slug=slug).exists():
                slug = f"{original_slug}-{counter}"
                counter += 1
            
            product = product_table.objects.create(
                name=name,
                slug=slug,
                description=description,
                price=price,
                old_price=old_price,
                choose_category=category,
                choose_brand=brand,
                image=image,
                is_active=True,
                stock=10  # Default stock
            )
            
            messages.success(request, f"Product '{name}' has been added successfully!")
            return redirect('index')
            
        except Exception as e:
            messages.error(request, f"Error adding product: {str(e)}")
            return redirect('index')
    
    return redirect('index')