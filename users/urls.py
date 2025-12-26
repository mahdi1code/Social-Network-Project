from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path('',views.index, name = 'index'),
    path('login/', views.user_login, name = 'login'),
    path('logout/', views.logout_user, name = 'logout'),
    path('password_change/', auth_views.PasswordChangeView.as_view(template_name = 'users/password_change_form.html'), name = 'password_change'),#فرمی به کاربر نشان میده که پسوردقبلی و جدید را وارد کند
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(template_name = 'users/password_change_done.html'), name = 'password_change_done'),#پس ازموفقیت درتغییرپسوردبه این صفحه منتقل میشود
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name = 'users/password_reset_form.html'), name = 'password_reset'),#کاربرایمیلش را وارد میکنه ولینک تغییرپسوردبراش واردمیشود
    path('password_reset/done', auth_views.PasswordResetDoneView.as_view(template_name = 'users/password_reset_done.html'), name = 'password_reset_done'),#بعدازاین که کاربرایمیل راواردکردولینک برای کاربرارسال شدبه این صفحه منتقل میشود
    path('reset/<uidb64>/<token>', auth_views.PasswordResetConfirmView.as_view(template_name = 'users/password_reset_confirm.html'), name = 'password_reset_confirm'),#این صفحه همون لینکی هست که برای کاربرارسال میشود
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name = 'users/password_reset_complete.html'), name = 'password_reset_complete'),#وقتی کاربررمزرو با موفقیت عوض کردبه این صفحه منتقل میشود
    path('register/', views.register, name = 'register'),
    path('edit/', views.edit, name = 'edit')
]
