from django.db import models
from django.conf import settings


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Shelf(models.Model):
    code = models.CharField(max_length=10, unique=True)
    is_full = models.BooleanField(default=False)

    def __str__(self):
        return self.code


class Book(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    genre = models.ForeignKey(Genre, on_delete=models.PROTECT)
    author = models.ForeignKey(Author, on_delete=models.PROTECT)
    shelf = models.ForeignKey(Shelf, on_delete=models.SET_NULL, null=True, blank=True)
    total_copies = models.PositiveIntegerField()
    available_copies = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title


class Loan(models.Model):
    Loan_choices = [
        ('B', 'Borrowed'),
        ('R', 'Returned'),
        ('L', 'Late')
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(choices=Loan_choices, max_length=1, default='B')
    borrowed_on = models.DateTimeField(auto_now_add=True)
    returned_on = models.DateTimeField(null=True, blank=True)
    due_date = models.DateField()

    def __str__(self):
        return f"Loan #{self.id} - {self.user}"


class LoanItem(models.Model):
    loan = models.ForeignKey(Loan, related_name='items', on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.PROTECT)


class Review(models.Model):
    rating_choices = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, related_name='reviews', on_delete=models.CASCADE)
    rating = models.IntegerField(choices=rating_choices)
    comment = models.CharField(max_length=100)
