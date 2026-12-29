from rest_framework import serializers
from django.core.mail import send_mail

from app.models import Recipie, MyUser, Review


class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipie
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = MyUser
        fields = [
            "username",
            "password",
            "email",
            "first_name",
            "last_name",

        ]

        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):

        user = MyUser.objects.create_user(**validated_data)

        send_mail(
            "Registration Confirmation",
            f"""
            Hello Your account has been created successfully.
            Thank you for registering with our Recipe API.
            """,
            "asree5915@gmail.com",
            [user.email],
            fail_silently=False
        )

        return user
# class ReviewSerializer(serializers.ModelSerializer):
# #     # user=serializers.StringRelatedField()
# #     # recipe=serializers.StringRelatedField()
#     user=serializers.SerializerMethodField()
#     message=serializers.SerializerMethodField()
# #
# #     # user=UserSerializer()
# #     # recipe=RecipeSerializer()
# #
# #     user = serializers.StringRelatedField()
# #     created=serializers.SerializerMethodField()
#     class Meta:
#         model = Review
#         fields = "__all__"
#         read_only_fields = ["user","created"]
#
    # def get_user(self,obj):
    #     return obj.User.username
#         # def get_message(self,obj):
#         #     return "hello"
#
#         def get_created(self,obj):
#             return obj.created.date()
class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    created = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = "__all__"
        read_only_fields = ["user","created","id"]

    def get_created(self, obj):
        return obj.created.date()