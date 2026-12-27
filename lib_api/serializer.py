from os import name

from rest_framework import serializers
from .models import *


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = "__all__"

class ShelfSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shelf
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'
        read_only_fields = ['user']


class LoanItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanItem
        fields = ['id', 'book']

class LoanSerializer(serializers.ModelSerializer):
    items = LoanItemSerializer(many=True)

    class Meta:
        model = Loan
        fields = ['id', 'user', 'loan_date', 'due_date', 'status', 'items']
        read_only_fields = ['user', 'loan_date']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        loan = Loan.objects.create(**validated_data)

        for item in items_data:
            book = item['book']
            if book.available_copies < 1:
                raise serializers.ValidationError(f"'{book.title}' is out of stock!")
            book.available_copies -= 1
            book.save()
            LoanItem.objects.create(loan=loan, book=book)

        return loan