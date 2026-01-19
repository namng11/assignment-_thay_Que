from django.http import JsonResponse
from .models import Customer

def api_user_detail(request, user_id):
    try:
        user = Customer.objects.get(id=user_id)
        return JsonResponse({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'address': user.address
        })
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)