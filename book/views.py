from django.shortcuts import render,redirect

from django.views import View

from .models import Book, Borrower

from .form import BookForm, BorrowerForm

# Create your views here.


class HomeView(View):

    template = 'book/home.html'

    def get(self, request):

        book_list = Book.objects.all()

        borrower_list = Borrower.objects.select_related('book').all()
        
        data = {'book_list': book_list, 'borrower_list': borrower_list}

        return render(request, self.template, context=data)
    
class AddBookView(View):

    template = 'book/add-book.html'

    page = 'Add-Book'

    form_class = BookForm   

    def get(self,request,*args,**kwargs):

        form = self.form_class()

        data = {'page':self.page,'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form = self.form_class(request.POST,request.FILES)

        if form.is_valid():

            form.save()

            return redirect('home')
        
        data = {'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
class New_BorrowerView(View):

    template = 'book/new-borrower.html'

    page = 'New-Borrower'

    form_class = BorrowerForm   

    def get(self,request,*args,**kwargs):

        form = self.form_class()

        data = {'page':self.page,'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form = self.form_class(request.POST,request.FILES)

        if form.is_valid():

            form.save()

            return redirect('home')
        
        data = {'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
class BookDetailView(View):

    template = 'book/book-detail.html'

    def get(self, request, book_id):

        book = Book.objects.get(id=book_id)

        data = {'book': book}

        return render(request, self.template, context=data)
    
class BookEditView(View):

    template = 'book/edit-book.html'

    page = 'Edit-Book'

    form_class = BookForm   

    def get(self,request,*args,**kwargs):

        book_id = kwargs.get('book_id')

        book = Book.objects.get(id=book_id)

        form = self.form_class(instance=book)

        data = {'page':self.page,'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        book_id = kwargs.get('book_id')

        book = Book.objects.get(id=book_id)

        form = self.form_class(request.POST,request.FILES,instance=book)

        if form.is_valid():

            form.save()

            return redirect('home')
        
        data = {'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
class BorrowerDetailView(View):

    template = 'book/borrower-detail.html'

    def get(self, request, borrower_id):

        borrower = Borrower.objects.get(id=borrower_id)

        data = {'borrower': borrower}

        return render(request, self.template, context=data)
    
class BorrowerEditView(View): 

    template = 'book/edit-borrower.html'

    page = 'Edit-Borrower'

    form_class = BorrowerForm

    def get(self, request, borrower_id):

        borrower = Borrower.objects.get(id=borrower_id)

        form = self.form_class(instance=borrower)

        data = {'page': self.page, 'form': form}

        return render(request, self.template, context=data)

    def post(self, request, borrower_id):

        borrower = Borrower.objects.get(id=borrower_id)

        form = self.form_class(request.POST, request.FILES, instance=borrower)

        if form.is_valid():

            form.save()

            return redirect('borrower_detail', borrower_id=borrower.id)

        data = {'form': form, 'page': self.page}

        return render(request, self.template, context=data)
    
class BorrowerListView(View):

    template = 'book/borrower-list.html'

    def get(self, request):

        borrower_list = Borrower.objects.select_related('book').all()

        data = {'borrower_list': borrower_list}

        return render(request, self.template, context=data)