from django.contrib import admin
from .models import Student, Reja


class StudentAdmin(admin.ModelAdmin):
    list_display = ('ism', 'yosh', 'kurs')
    search_fields = ('ism',)
    list_filter = ('kurs',)


class RejaAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'student', 'sana', 'bajarildi')
    search_fields = ('sarlavha', 'student__ism')
    list_filter = ('bajarildi', 'sana')
    autocomplete_fields = ('student',)
admin.site.register(Student, StudentAdmin)
admin.site.register(Reja, RejaAdmin)