from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import DeveloperStatusSerializers
# Create your views here.

class DeveloperStatusApiView(APIView):
    def get(self,request):
        users=User.objects.all()
        serializer=DeveloperStatusSerializers(users,many=True)
        return Response(serializer.data)