from django.db import models

import uuid

# Create your models here.

class BaseClass(models.Model):

    uuid = models.UUIDField(default=uuid.uuid4, unique=True)

    active_status = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now=True)

    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        abstract = True


class Book(BaseClass):

    id = models.AutoField(primary_key=True)

    title = models.CharField(max_length=50)

    author = models.CharField(max_length=50)

    publisher_date = models.DateField()

    isbn = models.CharField(max_length=20)

    class Meta:

        verbose_name = 'Books'

        verbose_name_plural = 'Books'

    def __str__(self):

        return self.title
    
class Borrower(models.Model):

    id = models.AutoField(primary_key=True)

    name = models.CharField(max_length=50)

    email = models.EmailField()

    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    borrow_date = models.DateField()

    class Meta:

        verbose_name = 'Borrowers'

        verbose_name_plural = 'Borrowers'

    def __str__(self):

        return self.name
    
