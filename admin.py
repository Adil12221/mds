from django.db import admin
from .models import Person, Book, Library, Reader

admin.site.register(Person)
admin.site.register(Book)
admin.site.register(Library)
admin.site.register(Reader)

