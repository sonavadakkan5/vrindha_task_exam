from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework import authentication,permissions

from api.models import User,Task

from api.serializers import UserSerializer,TaskSerializer

class SignUpView(APIView):

    def post(self,request,*args,**kwargs):

        data =request.data

        serializer_instance =UserSerializer(data=data)

        if serializer_instance.is_valid():

           serializer_instance.save()
            
           return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

class TaskCreateListView(APIView):

    authentication_classes=[authentication.BasicAuthentication]

    # permission_classes=[permissions.IsAuthenticated]

    def post(self,request,*args,**kwargs):

        data =request.data

        serializer_instance  =TaskSerializer(data=data)

        if serializer_instance.is_valid():

            serializer_instance.save(owner=request.user)


            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

    def get(self,request,*args,**kwargs):

        data =request.user

        qs =Task.objects.all()

        serializer_instance =TaskSerializer(qs,many=True)

        return Response(data=serializer_instance.data)


class TaskRetrieveUpdateDeleteView(APIView):

    authentication_classes=[authentication.BasicAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def get(self,request,*args,**kwargs):

        id =kwargs.get("pk")

        qs =Task.objects.get(id=id)

        serializer_instance =TaskSerializer(qs)

        return Response(data=serializer_instance.data)
    


    def delete(self,request,*args,**kwargs):

        id =kwargs.get("pk")


        Task.objects.get(id=id).delete()

        return Response({"message":"deleted"})
    
    
    def put(self,request,*args,**kwargs):

        id =kwargs.get("pk")

        serializer_instance  =TaskSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data =serializer_instance.validated_data

            Task.objects.filter(id=id).update()

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)

            







            




    





