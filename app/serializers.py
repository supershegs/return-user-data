from rest_framework import serializers
from django.urls import reverse
from .models import CustomUser

class UserSerializer(serializers.ModelSerializer):
    _links = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', '_links']

    def get__links(self, obj):
        request = self.context.get('request')
        return {
            'self': request.build_absolute_uri(reverse('user-detail', args=[obj.pk])),
            'update': request.build_absolute_uri(reverse('user-detail', args=[obj.pk])),
            'delete': request.build_absolute_uri(reverse('user-detail', args=[obj.pk])),
            'list': request.build_absolute_uri(reverse('user-list')),
        }
