from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model  = User
        fields = ('username', 'email', 'first_name', 'last_name')


class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = User


@admin.register(User)
class UserControl(UserAdmin):
    form     = CustomUserChangeForm
    add_form = CustomUserCreationForm

    # ── List view ─────────────────────────────────────────────
    list_display  = ['id', 'username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active', 'date_joined']
    list_filter   = ['is_staff', 'is_active', 'is_superuser']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering      = ['date_joined']

    # ── Edit view ─────────────────────────────────────────────
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {
            'fields': (),   # ← add your extra model fields here
        }),
    )

    # ── Create view ───────────────────────────────────────────
    add_fieldsets = (
        (None, {
            'fields': ('username', 'password1', 'password2'),
        }),
        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email'),
        }),
    )