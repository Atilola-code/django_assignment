from django.http import JsonResponse
from .models import Student
import json

# Create your views here.

def get_posts(request):
    if request.method == "GET":
        all_students_data = list(Student.objects.all().values())
        return JsonResponse({"message": "Get post data successful", "data": all_students_data})
    else:
        return JsonResponse({"message": "Invalid method. It is a GET request"}, status=405)
    
def create_posts(request):
    if request.method == "POST":
        decode_to_string = request.body.decode()
        convert_to_dict = json.loads(decode_to_string)

        Student.objects.create(
            name= convert_to_dict["name"],
            level= convert_to_dict["level"],
            course= convert_to_dict["course"]
        )
        return JsonResponse({"message": "Your post data has been created successfully."})
    else:
        return JsonResponse({"message": "Invalid method. It is a POST request"}, status=405)

def update_posts(request, student_id):
    if request.method == "PUT":
        decode_to_string = request.body.decode()
        convert_to_dict = json.loads(decode_to_string)
        updated_student = Student.objects.filter(id= student_id).update(
            name= convert_to_dict.get("name"),
            level= convert_to_dict.get("level"),
            course= convert_to_dict.get("course")
        )
        
        if updated_student == 0:
            return JsonResponse({"message": "Student not found"}, status=404)

        return JsonResponse({"message": "Your data has been updated successfully."})
    else:
        return JsonResponse({"message": "Invalid method. It is a PUT request"}, status=405)
    
def delete_posts(request, student_id):
    if request.method == "DELETE":
        student = Student.objects.get(id= student_id)
        student.delete()
        return JsonResponse({"message": "Your data has been deleted successfully."}, status=204)
    else:
        return JsonResponse({"message": "Invalid method. It is a DELETE request"}, status=405)

    


