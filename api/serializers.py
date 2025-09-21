from .models import Post
from rest_framework import serializers
from notification.models import User
from rest_framework.response import Response



# MODEL BASED SERIALIZER
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = "__all__"





# SERIALIZERNING O'ZI BILAN YOZILGAN SERIALIZER
class Post2Serializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=50) 
    content = serializers.CharField()

    def create(self, validate_data):
        post = Post.objects.create(**validate_data)   
        return post   


    # BU YERDA INSTANCE KELADI VA MALUMOT O'ZGARADI. SAVE METODI AVTOMATIK CREATE VA UPDATE UCHUN
    # ISHLAYDI INSTANCE BO'SA UPDATE ISHLAYDI, AKS HOLDA CREATE ISHLAYDI
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title) # AGAR TITLE BO'LMASA INSTANSNI O'ZI QOLADI
        instance.content = validated_data.get('content', instance.content)    
        instance.save()
        return instance 
    

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["username", "email", "password"]
        extra_kwargs = {
            'password': {"write_only": True}
        }    


    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user