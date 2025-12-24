#malumolar base dagi malumotlarn jsonga va jsondan textga ogiradi
# from rest_framework import serializers
# from .models import Person
# class PersonSerializers(serializers.Serializer):
#     username = serializers.Charfield(max_lenght=255)
#     first_name =serializers.Charfield(max_lenght=255)
#     last_name =serializers.Charfield(max_lenght=255)
#     age = serializers.InterField()
#     email=serializers.EmailField()
#     phone_number=serializers.Charfield(max_lenght=50)
#     about = serializers.TextField(auto_now_add=True)




# malumotlar basedagi malumotlar jsonga va jsondan textga ogirish

from rest_framework import serializers
from .models import Person
# serializerni yaratishni 2 xil usuli bor
#1.Seralizer -serializerni qolda yaratishu uchun
#2. ModelSerializer=teyyor yaratadigan funksiya


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model=Person
        fields =["username","first_name","last_name","age","email","phone_number","about"]


#pip install djangorestframework