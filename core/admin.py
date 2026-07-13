from django.contrib import admin
from .models import Hacker, Vulnerability, Submission

@admin.register(Hacker)
class HackerAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'reputation_score', 'total_earnings', 'created_at']
    search_fields = ['username', 'email', 'full_name']
    list_filter = ['created_at']
    ordering = ['-reputation_score']

@admin.register(Vulnerability)
class VulnerabilityAdmin(admin.ModelAdmin):
    list_display = ['name', 'severity', 'cvss_score', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['severity', 'created_at']
    ordering = ['-cvss_score']

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['title', 'hacker', 'vulnerability', 'status', 'bounty_amount', 'submitted_at']
    search_fields = ['title', 'description', 'hacker__username']
    list_filter = ['status', 'vulnerability__severity', 'submitted_at']
    ordering = ['-submitted_at']
    list_editable = ['status']