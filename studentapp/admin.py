from django.contrib import admin

# Register your models here.
from .models import Student, Subject, Question, Option

# Inline for Option to be used in QuestionAdmin
class OptionInline(admin.TabularInline):
    model = Option
    extra = 4  # Show 4 option fields by default

# Custom admin for Question to include Option inlines
class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]
    list_display = ('text', 'subject', 'marks')
    list_filter = ('subject',)
    search_fields = ('text',)

# Register models
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Option)
