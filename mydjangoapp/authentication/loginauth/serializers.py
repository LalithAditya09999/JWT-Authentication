from rest_framework import serializers


class commentserializers(serializers.Serializer):

    username=serializers.EmailField(max_length=150)
    password=serializers.CharField(max_length=150)
    first_name= serializers.CharField(max_length=150)
    last_name=serializers.CharField(max_length=150)




    def __str__(self):
        return f"{self.username}, {self.first_name}, {self.last_name},{self.password}"

