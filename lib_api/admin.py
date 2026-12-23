from django.contrib import admin
from .models import *

# Register your models here.


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("id","name",)
    search_fields = ("name",)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name","country")
    search_fields = ("name","country")
    list_filter = ("country",)


@admin.register(Shelf)
class ShelfAdmin(admin.ModelAdmin):
    list_display =( "code","is_full")
    list_filter = ("is_full",)
    search_fields = ("code",)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'genre', 'shelf', 'price', 'available_copies', 'total_copies')
    list_filter = ('genre', 'author', 'shelf')
    search_fields = ('title', 'author__name', 'genre__name')
    list_editable = ('price', 'available_copies')
    autocomplete_fields = ('author', 'genre', 'shelf')



@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'user', 'rating', 'comment')
    list_filter = ('rating', 'book')
    search_fields = ('book__title', 'user__username', 'comment')
    autocomplete_fields = ('book',)


class LoanItemInline(admin.TabularInline):
    model = LoanItem
    extra = 1



@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'borrowed_on', 'due_date', 'returned_on')
    list_filter = ('status', 'borrowed_on', 'due_date')
    search_fields = ('user__username', 'user__email')
    list_editable = ('status',)
    readonly_fields = ('borrowed_on',)
    inlines = (LoanItemInline,)




