from django.http import JsonResponse
from asgiref.sync import sync_to_async
from .models import Course
import  asyncio

# Create your views here.
async def test(request):
        course=await sync_to_async(list)(Course.objects.all())
        # await sync_to_async(list)(Course.objects.all())
        await asyncio.sleep(2)
        return JsonResponse({"status": "ok"})


import time

def sync_view(request):
    time.sleep(2)
    return JsonResponse({"ok": True})
