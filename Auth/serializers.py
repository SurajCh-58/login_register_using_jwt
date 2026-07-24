from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User=get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,validators=[validate_password],style={"input_type":"password"})
    password_confirm=serializers.CharField(write_only=True,style={"input_type":"password"})

    class Meta:
        model=User
        fields=['username','first_name','last_name','email','password','password_confirm']
        extra_kwargs={
            'username':{'help_text':''},
            'first_name':{'required':True,'allow_blank':False},
            'last_name':{'required':True,'allow_blank':False},
            'email':{'required':True,'allow_blank':False},
        }

    def validate_email(self,value):
        email=value.strip().lower()
        queryset=User.objects.filter(email__iexact=email)
        if queryset.exists():
            raise serializers.ValidationError("Email already used")
        return email

    def validate_username(self,value):
        username=value.strip().lower()
        queryset=User.objects.filter(username__iexact=username)
        if queryset.exists():
            raise serializers.ValidationError({"username":"username already taken"})
        return username
    
    def validate(self,attrs):
        password=attrs.get('password')
        password_confirm=attrs.get('password_confirm')
        if password != password_confirm:
            raise serializers.ValidationError({"password_confirm":"passwords don not match"})
        return attrs
    
    def create(self,validated_data):
        validated_data.pop("password_confirm")
        return User.objects.create_user(**validated_data)

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','first_name','last_name','email']

    def validate_username(self,value):
        instance=self.instance
        username=value.strip().lower()
        queryset_username=User.objects.filter(username__iexact=username)
        if instance:
            queryset_username=queryset_username.exclude(pk=instance.pk)
        if queryset_username.exists():
            raise serializers.ValidationError({"username":"Username already taken"})
        return username
    
    def validate_email(self,value):
        instance=self.instance
        email=value.strip().lower()
        queryset_email=User.objects.filter(email__iexact=email)
        if instance:
            queryset_email=queryset_email.exclude(pk=instance.pk)
        if queryset_email.exists():
            raise serializers.ValidationError({"email":"Email already exist"})
        return email

class CustomTokenSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        token=super().get_token(user)
        token['username']=user.username
        token['first_name']=user.first_name
        token['last_name']=user.last_name
        token['email']=user.email
        return token