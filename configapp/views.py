import json
import os
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# JSON fayl manzili
FILE_PATH = os.path.join(settings.BASE_DIR, "students.json")


# 🔹 JSON fayldan o‘qish
def read_students():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


# 🔹 JSON faylga yozish
def write_students(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


class StudentAPI(APIView):
    # GET - hamma studentlarni chiqarish
    def get(self, request):
        students = read_students()
        return Response(students)

    # POST - yangi student qo‘shish
    def post(self, request):
        students = read_students()
        new_student = request.data
        new_student["id"] = len(students) + 1  # avtomatik ID
        students.append(new_student)
        write_students(students)
        return Response(
            {"message": "Student qo‘shildi!", "student": new_student},
            status=status.HTTP_201_CREATED,
        )
