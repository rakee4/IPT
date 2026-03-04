import json

from django.shortcuts import render

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import User, Post

# Create Operations for User and Post

@csrf_exempt #Create User
def create_user(request):
    if request.method == 'POST' 'PATCH':
        try:
            data = json.loads(request.body)
            username = User.objects.create(username=data['username'],email=data['email'])
            return JsonResponse({'id': username.id, 'message': 'User created successfully'}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
        
@csrf_exempt #Create Post
def create_post(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            author = User.objects.get(id=data['author'])
            post = Post.objects.create(content=data['content'], author=author)
            return JsonResponse({'id': post.id, 'message': 'Post created successfully'}, status=201)
        
        except User.DoesNotExist:
            return JsonResponse({'error': 'Author not found.'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
        
# Read
def get_user(request): #Read User 
    try:
        users = list(User.objects.values('id', 'username', 'email', 'created_at'))
        return JsonResponse(users, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
    
def get_post(request): #Read Post
    try:
        posts = list(Post.objects.values('id', 'content', 'author_id', 'created_at'))
        return JsonResponse(posts, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
    
# Update
@csrf_exempt #update User
def update_user(request, user_id):
    if request.method in ['PUT','PATCH']:
        try:
            data = json.loads(request.body)
            user = User.objects.get(id=user_id)
            user.username = data.get('username', user.username)
            user.email = data.get('email', user.email)
            user.save()
            return JsonResponse({'id': user.id, 'message': 'User updated successfully'}, status=200)
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
        

@csrf_exempt #Update Post
def update_post(request, post_id):
    if request.method in ['PUT','PATCH']:
        try:
            data = json.loads(request.body)
            post = Post.objects.get(id=post_id)
            post.content = data.get('content', post.content)

            # Optional: allow changing author if provided
            if 'author_id' in data:
                post.author_id = data['author_id']

            post.save()
            return JsonResponse({'id': post.id, 'message': 'Post updated successfully'}, status=200)
        except Post.DoesNotExist:
            return JsonResponse({'error': 'Post not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
        

# Delete
@csrf_exempt  # Delete User
def delete_user(request, user_id):
    if request.method == 'DELETE':
        try:
            user = User.objects.get(id=user_id)
            user.delete()
            return JsonResponse({'message': 'User deleted successfully'}, status=200)
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        
@csrf_exempt#Delete Post
def delete_post(request, post_id):
    if request.method == 'DELETE':
        try:
            post = Post.objects.get(id=post_id)
            post.delete()
            return JsonResponse({'message': 'Post deleted successfully'}, status=200)
        except Post.DoesNotExist:
            return JsonResponse({'error': 'Post not found'}, status=404)