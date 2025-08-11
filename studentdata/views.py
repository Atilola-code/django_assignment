from django.http import JsonResponse
import json

students = [
    {"id": 1, "name": "John Doe", "level": "100", "course": "Computer Science"},
    {"id": 2, "name": "Aisha Bello", "level": "200", "course": "Information Technology"},
    {"id": 3, "name": "Emeka Obi", "level": "300", "course": "Software Engineering"}
]

# Create your views here.

#CRUD operations for posts
def get_posts(request):
    if request.method == "GET":
        level = request.GET.get("level")
        if level == None:
            return JsonResponse({"message": "Get post successful", "data": students})
        filtered_student = []
        for data in students:
            if level.strip().lower() == data["level"].lower():
                filtered_student.append(data)
        else:
            return JsonResponse({"message": "Get post successful", "data": filtered_student})
    else:
         return JsonResponse({"message": "Invalid method. It is a GET request"}, status=405)
    
def create_posts(request):
    if request.method == "POST":
        decode_to_string = request.body.decode()
        dict_conversion = json.loads(decode_to_string)
        students.append({"id": len(students) + 1, **dict_conversion})
        return JsonResponse({"message": "Post are created successfully"})
    else:
         return JsonResponse({"message": "Invalid method. It is a POST request"}, status=201)
    
def update_posts(request, id):
    if  request.method == "PUT":
        decode_to_string = request.body.decode()
        dict_conversion = json.loads(decode_to_string)
        for data in students:
            if id == data["id"]:
                data["course"] = dict_conversion["course"]
        return JsonResponse({"message": "Put are created successfully"})
    else:
         return JsonResponse({"message": "Invalid method. It is a PUT request"}, status=405)
    
def delete_posts(request, id):
    if request.method == "DELETE":
        students.pop(id - 1)
        return JsonResponse({"message": "Delete are created successfully"}, status=204)
    else:
         return JsonResponse({"message": "Invalid method. It is a PUT request"}, status=405)


