from opcode import i

from django.contrib.auth import authenticate
from django.db.migrations import serializer
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from rest_framework import status, request
from rest_framework.authtoken.models import Token
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from app.models import Recipie, Review
from app.permissions import IsOwner
from app.serializers import RecipeSerializer, UserSerializer,ReviewSerializer

# Create your views here.

#
# class RecipieList(APIView):
#     def get(self,request):
#         r=Recipie.objects.all()
#         serializers=RecipeSerializer(r,many=True)
#         return Response(serializers.data,status=status.HTTP_200_OK)
#     def post(self,request):
#         serializers=RecipeSerializer(data=request.data)
#         if(serializers.is_valid()):
#             serializers.save()
#             return Response({"message":"Recipe added"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
# class RecipieDetail(APIView):
#     def get(self,request,id):
#         r=get_object_or_404(Recipie,id=id)
#         serializers=RecipeSerializer(r)
#         return Response(serializers.data,status=status.HTTP_200_OK)
#     def put(self,request,id):
#         r=get_object_or_404(Recipie,id=id)
#         serializers=RecipeSerializer(r,data=request.data)
#         if(serializers.is_valid()):
#             serializers.save()
#             return Response({'msg':'updated'},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
#     def patch(self,request,id):
#         r=get_object_or_404(Recipie,id=id)
#         serializers=RecipeSerializer(r,data=request.data,partial=True)
#         if(serializers.is_valid()):
#             serializers.save()
#             return Response({'msg':'partially updated'},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
#     def delete(self,request,id):
#         r=get_object_or_404(Recipie,id=id)
#         r.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

from rest_framework import mixins,generics
class RecipieList(mixins.ListModelMixin,
                  mixins.CreateModelMixin,
                  generics.GenericAPIView):
    queryset = Recipie.objects.all()
    serializer_class = RecipeSerializer
    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)
class RecipieDetail(mixins.RetrieveModelMixin,
                mixins.UpdateModelMixin,
                mixins.DestroyModelMixin,
                generics.GenericAPIView):
    queryset = Recipie.objects.all()
    serializer_class = RecipeSerializer
    def get(self,request,pk):
        return self.retrieve(request,pk)
    def put(self,request,pk):
        return self.update(request,pk)
    def patch(self,request,pk):
        return self.partial_update(request,pk)
    def delete(self,request,pk):
        return self.destroy(request,pk)



# class SearchAPI(APIView):
#     def get(self,request):
#         query = self.request.query_params.get('search')
#         r = Recipie.objects.filter(Q(recipe_name__icontains=query) |
#                                 Q(ingrediants__icontains=query))
#         if not r.exists():
#             return Response({'msg':'no search result'},status=status.HTTP_404_NOT_FOUND)
#         serializer = RecipeSerializer(r, many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)

class SearchAPI(generics.ListAPIView):
    queryset =Recipie.objects.filter()
    serializer_class = RecipeSerializer

    filter_backends = [SearchFilter]
    search_fields = ['recipie_name','ingredients']
class RegisterAPIView(APIView):
    def post(self,request):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'created user account successfully'},status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


# class LoginAPIView(APIView):
#     def post(self, request):
#         u=request.data.get('username')
#         p=request.data.get('password')
#
#         user=authenticate(username=u,password=p)
#
#         if user:
#             token,created= Token.objects.get_or_create(user=user)
#             print(token)
#             print(created)
#             return Response({'Token':token.key},status=status.HTTP_200_OK)
#         else:
#             return Response({'error':'Invalid Credentials'},status=status.HTTP_401_UNAUTHORIZED)

class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        request.auth.delete()
        return Response({'msg':'logout successfully'},status=status.HTTP_200_OK)

# class createReview(APIView):
#     permission_classes = [IsAuthenticated]
#     def post(self,request):
#         print(request.user)
#         serializer = ReviewSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(user=request.user)
#             return Response({'msg':'created review successfully'},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class CreateReview(mixins.CreateModelMixin,
                   generics.GenericAPIView):

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)
    def post(self,request):
        return self.create(request)

class ReadReview(APIView):
    def get(self,request,i):
        r=Review.objects.filter(recipe__id=i)
        serializer=ReviewSerializer(r,many=True)
        return Response(serializer.data)

    # update review
# class UpdateReview(APIView):
#     permission_classes = [IsAuthenticated]
#     def put(self,request,id):
#         r=get_object_or_404(Review,id=id)
#         serializers=ReviewSerializer(r,data=request.data)
#         if(serializers.is_valid()):
#             serializers.save(user=request.user)
#             return Response({'msg':'updated'},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
from app.permissions import IsOwner
class UpdateReview(generics.UpdateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated,IsOwner]

