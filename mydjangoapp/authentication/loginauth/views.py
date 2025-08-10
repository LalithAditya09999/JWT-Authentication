

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate,login
# from django.contrib.auth.models import User
from .models import user
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import make_password, check_password
from django.http import HttpResponse
from .serializers import commentserializers
from rest_framework.decorators import api_view
import json
from django.http import JsonResponse

def home(request):
     return render(request, 'loginauth/login.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'Both fields are required.')
            return redirect('/login/')


        user = authenticate(username=username, password=password)

        if user is not None:
            login(request,user)
            return redirect('/home/')

            
        if user is None:
            messages.error(request, "Invalid username or password.")
            return redirect('/login/')
            
        login(request, user)
        return redirect('/home/')

    return render(request, 'loginauth/login.html')


@csrf_exempt

def register_page(request):
    if request.method == 'POST':
        data=json.load(request)
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        hash=hashed(password)


        if not all([first_name, last_name, username, password]):
            messages.error(request, "All fields are required.")
            return redirect('/register/')

        if len(password) < 6:
            messages.error(request, "Password must be at least 6 characters long.")
            return redirect('/register/')

        if user.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('/register/')
    
        user.objects.create(
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=hash
        )
    queryset = user.objects.all()  
    context = {'userinfo': queryset}
    return render(request, 'loginauth/register.html', context)
def some_view(request):
    messages.success(request, "Account created successfully!")
    
def hashed(passwords):
    hashedpasswords=make_password(passwords)
    return hashedpasswords
@csrf_exempt
def passwordchange(request):
    if request.method=='POST':
        data=request.POST
        username=data.get('username')

        usser=data.get('passwordchange')
        print(usser, 'usserpassword')
        passwordhashed='passwordchange'
        passwordhashed=hashed(usser)
        return HttpResponse ('passwordupdated')
        
         
@csrf_exempt  
def delete_account(request):
    if request.method == 'POST':
        data=json.load(request)
        username = data.get('username')
        password = data.get('passwordchange')  

        print(data, 'data')
        print(username, 'username')
        print(password, 'password')
        user5 = user.objects.filter(username=username)
        user_password=user.objects.filter(username=username).values('password').first()
        print(user,'user')
        print(user_password,'passwordhashed')
        print(user)
      
        if user5:
            print("i")
            if check_password(password, user_password['password']):
                user5.delete()
                return HttpResponse("Account deleted successfully")
        else:
            return HttpResponse("Wrong password")
    
    return HttpResponse("0")

# @csrf_exempt
# # def update_user(request):
#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body.decode('utf-8'))

#             username = data.get('username')
#             password= data.get('password')
#             user_1 = user.objects.filter(username=username).values('password')
#             if user_1:
            


#             if not username:
#                 return JsonResponse({'error': 'Username is required to identify the user.'})

#             try:
#                 user_1 = user.objects.get(username=username)
#             except user.DoesNotExist:
#                 return JsonResponse({'error': 'User not found.'})

          

#             user.save()

#             return JsonResponse({'message': 'User updated successfully.'})

#         except json.JSONDecodeError:
#             # return JsonResponse({'error': 'Invalid JSON.'})

  

@api_view(['POST'])
def test_serializer_view(request):
    serializer = commentserializers(data=request.data)
    if serializer.is_valid():
        return Response(serializer.validated_data)
    return Response(serializer.errors, status=400)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def protected_view(request):
     return Response({'message': f'Hello, {request.user.username}! This is a protected endpoint.'})











