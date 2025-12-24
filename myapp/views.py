from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.views import Response
from rest_framework.views import status
from .models import Person
from .serializer import PersonSerializer

class PersonaApiView(APIView):
    def gets(self,request):
        person =Person.objects.all()
        serializer =PersonSerializer(person,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer =PersonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
