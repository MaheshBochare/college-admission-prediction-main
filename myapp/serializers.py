# serializers.py
from rest_framework import serializers
from .models import (
    DatasetUpload, CollegeCutoff, cutoffrank, College_data, 
    seatmatrix, predictor, FeaturedCollege, QuickLink, 
    Statistic, ContactQuery, ApprovedGmail
)


class DatasetUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = DatasetUpload
        fields = '__all__'


class CollegeCutoffSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollegeCutoff
        fields = '__all__'


class CutoffRankSerializer(serializers.ModelSerializer):
    class Meta:
        model = cutoffrank
        fields = '__all__'


class CollegeDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = College_data
        fields = '__all__'


class SeatMatrixSerializer(serializers.ModelSerializer):
    class Meta:
        model = seatmatrix
        fields = '__all__'


class PredictorSerializer(serializers.ModelSerializer):
    class Meta:
        model = predictor
        fields = '__all__'


class FeaturedCollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeaturedCollege
        fields = '__all__'


class QuickLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuickLink
        fields = '__all__'


class StatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = Statistic
        fields = '__all__'


class ContactQuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactQuery
        fields = '__all__'


class ApprovedGmailSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovedGmail
        fields = '__all__'


# Custom serializers for specific views
class PredictorInputSerializer(serializers.Serializer):
    rank = serializers.IntegerField(required=True)
    category = serializers.CharField(required=True, max_length=10)
    code_branches = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=True
    )


class OTPRequestSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)


class OTPLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    otp = serializers.CharField(required=True, max_length=6)


class ContactFormSerializer(serializers.Serializer):
    name = serializers.CharField(required=True, max_length=100)
    email = serializers.EmailField(required=True)
    message = serializers.CharField(required=True)


class SearchSerializer(serializers.Serializer):
    query = serializers.CharField(required=True, max_length=100)
    page = serializers.IntegerField(default=1, min_value=1)


class CutoffFilterSerializer(serializers.Serializer):
    branches = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    college_types = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    categories = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    rounds = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    years = serializers.ListField(
        child=serializers.CharField(max_length=4),
        required=False
    )
    streams = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    sort_by = serializers.CharField(required=False)
    order = serializers.CharField(required=False, default='asc')


class SeatMatrixFilterSerializer(serializers.Serializer):
    Branches = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
    CollegeCodes = serializers.ListField(
        child=serializers.CharField(max_length=100),
        required=False
    )
# serializers.py - Add these search-specific serializers

class SearchQuerySerializer(serializers.Serializer):
    query = serializers.CharField(
        required=True, 
        max_length=100,
        help_text="Search query for colleges, branches, locations, etc."
    )
    page = serializers.IntegerField(
        default=1, 
        min_value=1,
        help_text="Page number for pagination"
    )
    page_size = serializers.IntegerField(
        default=10, 
        min_value=1, 
        max_value=100,
        help_text="Number of results per page"
    )
    search_type = serializers.ChoiceField(
        choices=[
            ('all', 'All Fields'),
            ('college', 'College Name'),
            ('branch', 'Branch'),
            ('location', 'Location'),
            ('course', 'Course'),
        ],
        default='all',
        help_text="Type of search to perform"
    )
    sort_by = serializers.ChoiceField(
        choices=[
            ('relevance', 'Relevance'),
            ('name', 'College Name'),
            ('fee', 'Course Fee'),
            ('rating', 'Rating'),
            ('cutoff', 'Cutoff Rank'),
        ],
        default='relevance',
        required=False
    )
    sort_order = serializers.ChoiceField(
        choices=[('asc', 'Ascending'), ('desc', 'Descending')],
        default='asc',
        required=False
    )


class SearchSuggestionSerializer(serializers.Serializer):
    query = serializers.CharField(
        required=True, 
        max_length=100,
        help_text="Partial search query for suggestions"
    )
    limit = serializers.IntegerField(
        default=10, 
        min_value=1, 
        max_value=50,
        required=False
    )


class SearchResultSerializer(serializers.Serializer):
    id = serializers.CharField(help_text="Unique identifier")
    college = serializers.CharField(help_text="College name")
    location = serializers.CharField(help_text="College location")
    branches = serializers.CharField(help_text="Available branches")
    fee = serializers.CharField(help_text="Course fee")
    placement = serializers.CharField(help_text="Placement information")
    rating = serializers.CharField(help_text="User rating")
    accreditation = serializers.CharField(help_text="Accreditation status")
    cutoff = serializers.CharField(help_text="KCET cutoff rank")
    college_code = serializers.CharField(
        required=False, 
        help_text="College code for further queries"
    )


class SearchResponseSerializer(serializers.Serializer):
    query = serializers.CharField(help_text="Original search query")
    total_results = serializers.IntegerField(help_text="Total number of results")
    page = serializers.IntegerField(help_text="Current page number")
    page_size = serializers.IntegerField(help_text="Results per page")
    total_pages = serializers.IntegerField(help_text="Total pages available")
    results = SearchResultSerializer(many=True, help_text="Search results")
    search_type = serializers.CharField(help_text="Type of search performed")
    execution_time = serializers.FloatField(help_text="Search execution time in seconds")


class SuggestionResponseSerializer(serializers.Serializer):
    query = serializers.CharField(help_text="Original suggestion query")
    suggestions = serializers.ListField(
        child=serializers.CharField(),
        help_text="List of search suggestions"
    )
    total_suggestions = serializers.IntegerField(help_text="Number of suggestions")