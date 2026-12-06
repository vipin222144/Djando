
from rest_framework.decorators import api_view
from rest_framework.response import Response
from account.models import Subject
from .serializers import StudentSerializer
from rest_framework import status

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    Student = Subject.objects.all()
    

    serializer = StudentSerializer(Student, many=True)

    return Response(serializer.data)



@api_view(['POST'])
def create(request):

    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )