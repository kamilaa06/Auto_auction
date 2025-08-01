from .models import *
from rest_framework import serializers


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'status']


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'


class ModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Model
        fields =  '__all__'


class CarImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImages
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):
    sellers = UserProfileSimpleSerializer()
    models = ModelSerializer(many=True, read_only=True)
    brands = BrandSerializer(many=True, read_only=True)
    car_image = CarImagesSerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = ['id', 'car_image', 'year', 'fuel_type', 'transmission', 'mileage', 'price', 'description']


class AuctionSerializer(serializers.ModelSerializer):
    car_auctions =CarSerializer(many=True, read_only=True)

    class Meta:
        model = Aution
        fields = ['id', 'car_auctions', 'start_price', 'min_price', 'start_time', 'end_time', 'status']


class BidSerializer(serializers.ModelSerializer):
    buyer = UserProfileSimpleSerializer()

    class Meta:
        model = Bid
        fields = ['id', 'buyer', 'amount', 'create_date']


class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields =  '__all__'