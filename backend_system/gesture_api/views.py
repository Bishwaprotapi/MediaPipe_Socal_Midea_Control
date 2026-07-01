from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import GestureLog

@api_view(['POST'])
def save_gesture(request):
    gesture = request.data.get("gesture")
    GestureLog.objects.create(gesture=gesture)
    return Response({"status": "saved"})