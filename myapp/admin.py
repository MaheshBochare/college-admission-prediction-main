# admin.py
from django.contrib import admin
from django.shortcuts import render, redirect
from django.urls import path
import tempfile
import os
import pandas as pd

from .models import (
    QuickLink, Statistic, FeaturedCollege, ApprovedGmail, 
    seatmatrix, predictor, cutoffrank, CollegeCutoff, ContactQuery
)
from .forms import CutoffDataUploadForm, UploadExcelForm
from . import utils
from import_export.admin import ImportExportModelAdmin
from django.views.decorators.csrf import csrf_exempt
from django import forms
from django.contrib import admin
from django.shortcuts import render, redirect


# Simple admin registrations
@admin.register(ApprovedGmail)
class ApprovedGmailAdmin(admin.ModelAdmin):
    list_display = ('email',)
    search_fields = ('email',)
    
    def add_approved_gmails(self, request, queryset):
        for obj in queryset:
            if not ApprovedGmail.objects.filter(email=obj.email).exists():
                ApprovedGmail.objects.create(email=obj.email)
        self.message_user(request, "Selected emails have been approved for login.")
    add_approved_gmails.short_description = "Add selected Gmail accounts to approved list"

@admin.register(ContactQuery)
class ContactQueryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email', 'message')

# ImportExport admins
@admin.register(seatmatrix)
class SeatMatrixAdmin(ImportExportModelAdmin):
    pass

@admin.register(predictor)
class PredictorAdmin(ImportExportModelAdmin):
    pass

@admin.register(cutoffrank)
class CutoffRankAdmin(ImportExportModelAdmin):
    pass

class UploadExcelForm(forms.Form):
    round_type = forms.CharField(max_length=10)
    year = forms.CharField(max_length=10)
    reset = forms.BooleanField(required=False)
    melt = forms.BooleanField(required=False)
    file = forms.FileField()

# CollegeCutoff Admin with Excel upload functionality
@admin.register(CollegeCutoff)
class CollegeCutoffAdmin(admin.ModelAdmin):
    list_per_page = 500 
    list_display = (
        'collegename', 'college_code', 'branch', 'code_branch',
        'stream', 'location', 'college_type', 'category',
        'round', 'year', 'cutoff'
    )
    search_fields = ("college_code", "branch", "stream", "year")
    list_filter = ('year', 'round', 'category', 'college_type', 'stream', 'location')
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("upload-excel/", self.admin_site.admin_view(self.upload_excel), name="upload_excel"),
            path("upload-cutoff/", self.admin_site.admin_view(self.upload_cutoff_data), name="upload_cutoff_data"),
        ]
        return custom_urls + urls

    def upload_excel(self, request):
        """
        Handle Excel upload using UploadExcelForm (with round_type, reset, melt options)
        """
        if request.method == "POST":
            form = UploadExcelForm(request.POST, request.FILES)
            if form.is_valid():
                try:
                    round_type = form.cleaned_data["round_type"]
                    year = form.cleaned_data["year"]
                    reset = form.cleaned_data["reset"]
                    melt = form.cleaned_data["melt"]
                    
                    file = request.FILES["file"]
                    
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
                        for chunk in file.chunks():
                            tmp.write(chunk)
                        tmp_path = tmp.name

                    # Process the data using utils
                    df = utils.process_and_merge_datasets(tmp_path, round_type, year, reset=reset, melt_result=melt)
                    
                    # Save to CollegeCutoff model
                    records = []
                    for _, row in df.iterrows():
                        # Handle both column naming conventions
                        college_name = row.get("collegename") or row.get("college name", "")
                        college_code = row.get("College Code", "")
                        branchcc = row.get("Brabchcc", "")
                        code_branch = row.get("code_branch", "")
                        stream = row.get("Stream", "")
                        location = row.get("Location", "")
                        college_type = row.get("College Type", "")
                        branch = row.get("Branch", "")
                        category = row.get("category", "")
                        round_val = row.get("round", "")
                        year_val = row.get("year", "")
                        cutoff_val = row.get("cutoff", "")
                        
                        # Only create record if we have essential data
                        if college_code and branch:
                            records.append(CollegeCutoff(
                                collegename=college_name,
                                college_code=college_code,
                                branchcc=branchcc,
                                code_branch=code_branch,
                                stream=stream,
                                location=location,
                                college_type=college_type,
                                branch=branch,
                                category=category,
                                round=round_val,
                                year=year_val,
                                cutoff=cutoff_val,
                            ))
                    
                    if records:
                        CollegeCutoff.objects.bulk_create(records, ignore_conflicts=True)
                        self.message_user(request, f"Successfully uploaded {len(records)} rows to CollegeCutoff.")
                    else:
                        self.message_user(request, "No valid records found to upload.", level='warning')
                    
                    # Clean up temporary file
                    os.remove(tmp_path)
                    
                    return redirect("..")
                    
                except Exception as e:
                    self.message_user(request, f"Error processing file: {str(e)}", level='error')
                    # Clean up temporary file in case of error
                    if 'tmp_path' in locals():
                        try:
                            os.remove(tmp_path)
                        except:
                            pass
                    return redirect(".")
        else:
            form = UploadExcelForm()
        
        return render(request, 'admin/upload_excel.html', {'form': form})

    def upload_cutoff_data(self, request):
        """
        Handle Excel upload using CutoffDataUploadForm (simpler version)
        """
        if request.method == "POST":
            form = CutoffDataUploadForm(request.POST, request.FILES)
            if form.is_valid():
                try:
                    round_num = form.cleaned_data["round"]
                    year = form.cleaned_data["year"]
                    file = form.cleaned_data["file"]
                    
                    # Convert to string format expected by utils
                    round_type = str(round_num)
                    year_str = str(year)
                    
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
                        for chunk in file.chunks():
                            tmp.write(chunk)
                        tmp_path = tmp.name

                    # Process the data using utils with default options
                    df = utils.process_and_merge_datasets(
                        tmp_path, 
                        round_type, 
                        year_str, 
                        reset=False, 
                        melt_result=True  # Default to melted format for CollegeCutoff
                    )
                    
                    # Save to CollegeCutoff model
                    records = []
                    for _, row in df.iterrows():
                        college_name = row.get("collegename") or row.get("college name", "")
                        college_code = row.get("College Code", "")
                        branchcc = row.get("Brabchcc", "")
                        code_branch = row.get("code_branch", "")
                        stream = row.get("Stream", "")
                        location = row.get("Location", "")
                        college_type = row.get("College Type", "")
                        branch = row.get("Branch", "")
                        category = row.get("category", "")
                        round_val = row.get("round", "")
                        year_val = row.get("year", "")
                        cutoff_val = row.get("cutoff", "")
                        
                        if college_code and branch:
                            records.append(CollegeCutoff(
                                collegename=college_name,
                                college_code=college_code,
                                branchcc=branchcc,
                                code_branch=code_branch,
                                stream=stream,
                                location=location,
                                college_type=college_type,
                                branch=branch,
                                category=category,
                                round=round_val,
                                year=year_val,
                                cutoff=cutoff_val,
                            ))
                    
                    if records:
                        CollegeCutoff.objects.bulk_create(records, ignore_conflicts=True)
                        self.message_user(request, f"Successfully uploaded {len(records)} rows using CutoffDataUploadForm.")
                    else:
                        self.message_user(request, "No valid records found to upload.", level='warning')
                    
                    os.remove(tmp_path)
                    return redirect("..")
                    
                except Exception as e:
                    self.message_user(request, f"Error processing file: {str(e)}", level='error')
                    if 'tmp_path' in locals():
                        try:
                            os.remove(tmp_path)
                        except:
                            pass
                    return redirect(".")
        else:
            form = CutoffDataUploadForm()
        
        return render(request, 'admin/upload_cutoff_data.html', {'form': form})

# Register remaining models
admin.site.register(QuickLink)
admin.site.register(Statistic)
admin.site.register(FeaturedCollege)