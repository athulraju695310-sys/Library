from django.urls import path

from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('add-book/', views.AddBookView.as_view(), name='add_book'),
    path('new-borrower/', views.New_BorrowerView.as_view(), name='new_borrower'),
    path('edit-book/<int:book_id>/', views.BookEditView.as_view(), name='edit_book'),
    path('book/<int:book_id>/', views.BookDetailView.as_view(), name='book_detail'),
    path('borrower/<int:borrower_id>/', views.BorrowerDetailView.as_view(), name='borrower_detail'),
    path('edit-borrower/<int:borrower_id>/', views.BorrowerEditView.as_view(), name='edit_borrower'),
    path('borrower-list/', views.BorrowerListView.as_view(), name='borrower_list'),
]