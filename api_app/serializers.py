from rest_framework import serializers
from account.models import Subject

class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Subject
        fields = '__all__'