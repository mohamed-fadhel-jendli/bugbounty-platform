from django.db import models
from django.utils import timezone

# Model: Hacker (chercheurs en sécurité)
class Hacker(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=200, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    reputation_score = models.IntegerField(default=0)
    total_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'hackers'
        ordering = ['-reputation_score']

# Model: Vulnerability (types de vulnérabilités)
class Vulnerability(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    severity = models.CharField(
        max_length=20,
        choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High'), ('Critical', 'Critical')]
    )
    cvss_score = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.severity})"

    class Meta:
        db_table = 'vulnerabilities'

# Model: Submission (rapports de bugs)
class Submission(models.Model):
    hacker = models.ForeignKey(Hacker, on_delete=models.CASCADE, related_name='submissions')
    vulnerability = models.ForeignKey(Vulnerability, on_delete=models.CASCADE, related_name='submissions')
    title = models.CharField(max_length=300)
    description = models.TextField()
    steps_to_reproduce = models.TextField()
    impact = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=[('New', 'New'), ('Triaged', 'Triaged'), ('In Review', 'In Review'), ('Resolved', 'Resolved'), ('Rejected', 'Rejected')],
        default='New'
    )
    bounty_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'submissions'
        ordering = ['-submitted_at']