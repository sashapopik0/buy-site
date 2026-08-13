import stripe
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.conf import settings
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_GET
from .models import Item

stripe.api_key = settings.STRIPE_SECRET_KEY

def index_page(request) -> HttpResponse:
    all_items = Item.objects.all()
    context = {
        "page_name": "Главная страница",
        "items_list" : all_items
    }
    return render(request, "index_page.html", context)

@require_GET
def buy_item(request, item_id: int) -> JsonResponse:
    item = get_object_or_404(Item, pk=item_id)
    domain_url = request.build_absolute_uri('/')
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency':'usd',
                    'product_data': {
                        'name': item.name,
                    },
                    'unit_amount': int(item.price * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=domain_url + 'success?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=domain_url + 'cancel',
        )
        return JsonResponse({'id': session.id, 'url': session.url})

    except stripe.error.StripeError as e:
        return JsonResponse({'error': str(e)}, status=400)

@require_GET
def get_item(request, item_id: int) -> HttpResponse:
    item = get_object_or_404(Item, pk=item_id)
    context = {
        'page_name': "Информация о товаре",
        'item_id': item.id,
        'item_name': item.name,
        'item_description': item.description,
        'item_price': item.price
    }
    return render(request, "info_item.html", context)

@require_GET
def success_page(request) -> HttpResponse:
    session_id = request.GET.get('session_id')
    
    if not session_id:
        return redirect('/')

    try:
        session = stripe.checkout.Session.retrieve(session_id)
    except stripe.error.StripeError:
        return redirect("/")

    if session.payment_status != "paid": 
        return render(request, 'cancel.html')

    context={
        'page_name': 'Оплата прошла успешно',
        'customer_email': session.customer_details.email if session.customer_details else None,
        'amount_total': session.amount_total / 100,
        'currency': session.currency,
    }

    return render(request,'success.html',context)

@require_GET
def cancel_page(request) -> HttpResponse:
    context = {
        'page_name': "Отмена"
    }
    return render(request, "cancel.html", context) 