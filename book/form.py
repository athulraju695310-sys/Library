from django import forms

from .models import Book,Borrower   

class BookForm(forms.ModelForm):

    class Meta:

        model = Book

        exclude = ['uuid','active_status','created_at','updated_at']

        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter the Book Name'}),

            'author':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter the Author Name'}),

            'publisher_date':forms.DateInput(attrs={'class':'form-control','placeholder':'Enter the Publisher Date'}),

            'isbn':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter the ISBN Number'}),
             
              }
        
class BorrowerForm(forms.ModelForm):

    class Meta:

        model = Borrower

        fields = ['name', 'email', 'book', 'borrow_date']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Borrower Name'}),

            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Borrower Email'}),

            'book': forms.Select(attrs={'class': 'form-select'}),

            'borrow_date': forms.DateInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Borrow Date'}),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['book'].queryset = Book.objects.all().order_by('title')
        
        self.fields['book'].empty_label = 'Select a book'
        
