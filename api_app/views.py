

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from account.models import Subject
from .serializers import StudentSerializer

@api_view(['GET'])
def profile(request):
    Student = Subject.objects.all()

    serializer = StudentSerializer(Student, many=True)

    return Response(serializer.data)