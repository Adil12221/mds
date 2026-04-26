from django.db import models

# человек

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name
    
# книга
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return self.title

# библиотека
class Library(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    books = models.ManyToManyField(Book)

    def __str__(self):
        return self.name
# читатель
class Reader(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    library = models.ForeignKey(Library, on_delete=models.CASCADE)
    borrowed_books = models.ManyToManyField(Book)

    def __str__(self):
        return self.person.name
