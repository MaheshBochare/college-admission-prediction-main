# forms.py
from django import forms
from django.core.exceptions import ValidationError

class CutoffDataUploadForm(forms.Form):
    """
    Django Admin form for uploading Excel files to process cutoff data.
    """
    file = forms.FileField(help_text="Upload an Excel file containing cutoff data.")
    round = forms.IntegerField(help_text="Enter the round number.")
    year = forms.IntegerField(help_text="Enter the year.")

    def clean_file(self):
        """
        Validate that the uploaded file is an Excel file.
        """
        file = self.cleaned_data.get("file")
        if not file.name.endswith((".xls", ".xlsx")):
            raise ValidationError("Invalid file format. Please upload an Excel file.")
        return file

# Add the UploadExcelForm that matches your admin requirements
class UploadExcelForm(forms.Form):
    """
    Form for uploading Excel files with additional processing options.
    Used in Django admin for CollegeCutoff data upload.
    """
    round_type = forms.CharField(
        max_length=10, 
        help_text="Round type (e.g., 1, 2, etc.)"
    )
    year = forms.CharField(
        max_length=10,
        help_text="Year (e.g., 2024, 2023, etc.)"
    )
    reset = forms.BooleanField(
        required=False,
        help_text="Reset existing merged data before processing"
    )
    melt = forms.BooleanField(
        required=False, 
        help_text="Convert data to long format"
    )
    file = forms.FileField(
        help_text="Upload an Excel file containing cutoff data"
    )

    def clean_file(self):
        """
        Validate that the uploaded file is an Excel file.
        """
        file = self.cleaned_data.get("file")
        if file:
            if not file.name.endswith((".xls", ".xlsx")):
                raise ValidationError("Invalid file format. Please upload an Excel file.")
        return file