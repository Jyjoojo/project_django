from . import views
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('index/', views.index, name='index'),
    path('acceuil/', views.appli, name='appli'),
    path('acceuil/profil/<str:slug>/', views.ProfilDetailView.as_view(), name='profil'),
    path('acceuil/profil/edit/<int:pk>/', views.UserUpdateView.as_view(), name='profil_edit'),
    path('acceuil/compte/', views.PlateformeListView.as_view(), name='compte'),
    path('acceuil/compte/add/', views.PlateformeCreateView.as_view(), name='compte_add'),
    path('acceuil/compte/edit/<int:pk>/', views.PlateformeUpdateView.as_view(), name='plateforme_edit'),
    path('acceuil/notifications/', views.afficher_prix, name='notification'),
    path('login/', auth_views.LoginView.as_view(template_name='crypto/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    path('password_change/', auth_views.PasswordChangeView.as_view(template_name='crypto/update_profil.html'), name='password_change'),
    path("password_change/done/", auth_views.PasswordChangeDoneView.as_view(template_name='crypto/appli.html'), name="password_change_done"),

    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='crypto/password_reset.html'), name="password_reset"),
    path("password_reset/done/", auth_views.PasswordResetDoneView.as_view(template_name='crypto/password_message.html'), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name='crypto/password_reset_confirm.html'), name="password_reset_confirm"),
    path("reset/done/", auth_views.PasswordResetCompleteView.as_view(template_name='crypto/password_reset_complete.html'), name="password_reset_complete")
]
