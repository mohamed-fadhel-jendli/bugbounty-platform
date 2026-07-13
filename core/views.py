from django.shortcuts import render, get_object_or_404
from .models import Hacker, Vulnerability, Submission
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from django.db.models import Count
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from io import BytesIO
from django.http import HttpResponse

def home(request):
    recent_submissions = Submission.objects.all()[:10]
    top_hackers = Hacker.objects.all()[:5]
    context = {
        'recent_submissions': recent_submissions,
        'top_hackers': top_hackers,
    }
    return render(request, 'core/home.html', context)

def hacker_list(request):
    hackers = Hacker.objects.all()
    return render(request, 'core/hacker_list.html', {'hackers': hackers})

def hacker_detail(request, pk):
    hacker = get_object_or_404(Hacker, pk=pk)
    submissions = hacker.submissions.all()
    return render(request, 'core/hacker_detail.html', {'hacker': hacker, 'submissions': submissions})

def vulnerability_list(request):
    vulnerabilities = Vulnerability.objects.all()
    return render(request, 'core/vulnerability_list.html', {'vulnerabilities': vulnerabilities})

def submission_list(request):
    submissions = Submission.objects.all()
    return render(request, 'core/submission_list.html', {'submissions': submissions})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SubmissionForm
from .models import Submission, Hacker, Vulnerability

@login_required
def submit_vulnerability(request):
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.hacker = Hacker.objects.get(user=request.user)
            submission.status = 'New'
            submission.save()
            return redirect('core:home')
    else:
        form = SubmissionForm()
    return render(request, 'core/submit_vulnerability.html', {'form': form})
from django.contrib.auth.decorators import login_required 
from .forms import SubmissionForm 
from .models import Submission, Hacker, Vulnerability 
 
@login_required
def submit_vulnerability(request):
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            # Créer ou récupérer le hacker associé à l'utilisateur
            hacker, created = Hacker.objects.get_or_create(
                username=request.user.username,
                defaults={
                    'email': request.user.email,
                    'reputation_score': 0,
                    'total_earnings': 0
                }
            )
            submission.hacker = hacker
            submission.status = 'New'
            submission.save()
            return redirect('core:home')
    else:
        form = SubmissionForm()
    return render(request, 'core/submit_vulnerability.html', {'form': form})

from django.shortcuts import get_object_or_404
 
def vulnerability_detail(request, pk): 
    vulnerability = get_object_or_404(Vulnerability, pk=pk) 
    submissions = vulnerability.submissions.all() 
    return render(request, 'core/vulnerability_detail.html', { 
        'vulnerability': vulnerability, 
        'submissions': submissions 
    }) 
def submission_detail(request, pk):
    submission = get_object_or_404(Submission, pk=pk)
    return render(request, 'core/submission_detail.html', {
        'submission': submission
    })
def statistics(request):
    # Statistiques des soumissions par statut
    status_counts = Submission.objects.values('status').annotate(count=Count('id')).order_by('status')
    
    # Statistiques des vulnérabilités par sévérité
    severity_counts = Vulnerability.objects.values('severity').annotate(count=Count('id')).order_by('severity')
    
    # Top 5 hackers par nombre de soumissions
    top_hackers = Hacker.objects.annotate(submission_count=Count('submissions')).order_by('-submission_count')[:5]
    
    # Créer le graphique des statuts
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Graphique 1 : Soumissions par statut
    if status_counts:
        statuses = [item['status'] for item in status_counts]
        counts = [item['count'] for item in status_counts]
        colors = ['#17a2b8', '#ffc107', '#fd7e14', '#28a745', '#dc3545']
        ax1.bar(statuses, counts, color=colors[:len(statuses)])
        ax1.set_title('Soumissions par statut')
        ax1.set_xlabel('Statut')
        ax1.set_ylabel('Nombre')
        ax1.tick_params(axis='x', rotation=45)
    
    # Graphique 2 : Vulnérabilités par sévérité
    if severity_counts:
        severities = [item['severity'] for item in severity_counts]
        sev_counts = [item['count'] for item in severity_counts]
        colors_sev = ['#dc3545', '#fd7e14', '#ffc107', '#28a745']
        ax2.bar(severities, sev_counts, color=colors_sev[:len(severities)])
        ax2.set_title('Vulnérabilités par sévérité')
        ax2.set_xlabel('Sévérité')
        ax2.set_ylabel('Nombre')
        ax2.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    
    # Convertir le graphique en base64
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()
    plt.close()
    
    context = {
        'graph': graph,
        'total_submissions': Submission.objects.count(),
        'total_hackers': Hacker.objects.count(),
        'total_vulnerabilities': Vulnerability.objects.count(),
        'top_hackers': top_hackers,
    }
    
    return render(request, 'core/statistics.html', context)
def generate_pdf(request, pk):
    submission = get_object_or_404(Submission, pk=pk)
    
    # Créer un buffer pour le PDF
    buffer = BytesIO()
    
    # Créer le document PDF
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Container pour les éléments
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4a90e2'),
        spaceAfter=30,
        alignment=1  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#333333'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Titre
    elements.append(Paragraph("Rapport de Soumission - Bug Bounty Platform", title_style))
    elements.append(Spacer(10, 10))
    
    # Informations générales
    elements.append(Paragraph("Informations générales", heading_style))
    
    info_data = [
        ['Titre:', submission.title],
        ['Hacker:', submission.hacker.username],
        ['Vulnérabilité:', submission.vulnerability.name],
        ['Statut:', submission.status],
        ['Récompense:', f"{submission.bounty_amount or 0}€"],
        ['Soumis le:', submission.submitted_at.strftime('%d/%m/%Y à %H:%M')],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f5f5f5')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ]))
    
    elements.append(info_table)
    elements.append(Spacer(20, 20))
    
    # Description
    elements.append(Paragraph("Description", heading_style))
    elements.append(Paragraph(submission.description or "Aucune description", styles['Normal']))
    elements.append(Spacer(20, 20))
    
    # Étapes pour reproduire
    elements.append(Paragraph("Étapes pour reproduire", heading_style))
    elements.append(Paragraph(submission.steps_to_reproduce or "Non spécifiées", styles['Normal']))
    elements.append(Spacer(20, 20))
    
    # Impact
    elements.append(Paragraph("Impact", heading_style))
    elements.append(Paragraph(submission.impact or "Non spécifié", styles['Normal']))
    
    # Construire le PDF
    doc.build(elements)
    
    # Récupérer le contenu du buffer
    pdf = buffer.getvalue()
    buffer.close()
    
    # Créer la réponse HTTP
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="rapport_soumission_{pk}.pdf"'
    
    return response
def custom_page_not_found(request, exception):
    return render(request, 'core/404.html', status=404)

def custom_server_error(request):
    return render(request, 'core/500.html', status=500)