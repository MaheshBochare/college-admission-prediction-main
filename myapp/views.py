from django.shortcuts import redirect, render
from django.contrib import admin
from django.urls import path, include
from . import views  # your views
from django.contrib import admin
from django.urls import path, include
from . import views  # your views

from myapp import admin, views

# Create your views here.
# views.py (Refactored with Serializers)
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.core.paginator import Paginator
from urllib.parse import unquote
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.core.cache import cache
from django.contrib.auth.models import User
import json
import random
import logging
import pandas as pd
import numpy as np
import re

# Import your models and serializers
from .models import (
    predictor, FeaturedCollege, QuickLink, Statistic, 
    ContactQuery, ApprovedGmail, cutoffrank, seatmatrix
)
from .serializers import (
    OTPRequestSerializer, OTPLoginSerializer, ContactFormSerializer,
    SearchSerializer, CutoffFilterSerializer, SeatMatrixFilterSerializer,
    PredictorInputSerializer, FeaturedCollegeSerializer,
    QuickLinkSerializer, StatisticSerializer, ContactQuerySerializer
)

# Configure logging
logger = logging.getLogger(__name__)


# OTP and Authentication Views
def request_otp(request):
    """Handle OTP requests using serializer validation"""
    if request.method == 'POST':
        serializer = OTPRequestSerializer(data=request.POST)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            
            # Check if email is in ApprovedGmail model
            if not ApprovedGmail.objects.filter(email=email).exists():
                return JsonResponse({
                    'status': 'error', 
                    'message': 'Please subscribe! Not a member.'
                })
            # Generate and store OTP
            otp = str(random.randint(100000, 999999))
            cache.set(f'otp_{email}', otp, timeout=300)  # 5-minute expiry

            # Send OTP email
            try:
                send_mail(
                    'Your OTP for KCET Analyzer',
                    f'Your OTP is: {otp}',
                    settings.EMAIL_HOST_USER,
                    [email],
                    fail_silently=False,
                )
                return JsonResponse({
                    'status': 'success', 
                    'message': 'OTP sent to your email.'
                })
            except Exception as e:
                logger.error(f"Email sending failed: {e}")
                return JsonResponse({
                    'status': 'error', 
                    'message': 'Failed to send OTP. Please try again.'
                })
        else:
            return JsonResponse({
                'status': 'error', 
                'message': 'Invalid email address.'
            })
    
    return JsonResponse({
        'status': 'error', 
        'message': 'Invalid request method.'
    })


def login_view(request):
    """Handle OTP login using serializer validation"""
    if request.method == 'POST':
        serializer = OTPLoginSerializer(data=request.POST)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            otp = serializer.validated_data['otp']
            
            stored_otp = cache.get(f'otp_{email}')
            if stored_otp and stored_otp == otp:
                cache.delete(f'otp_{email}')

                # Get or create user
                user = User.objects.filter(email=email).first()
                if not user:
                    user = User.objects.create_user(username=email, email=email)

                auth_login(request, user)
                return redirect('home')
            else:
                return render(request, 'login.html', {
                    'error': 'Invalid or expired OTP.'
                })
        else:
            return render(request, 'login.html', {
                'error': 'Please provide valid email and OTP.'
            })
    
    return render(request, 'login.html')


# Data loading functions
def load_college_data():
    """Load college data with error handling"""
    try:
        df = pd.read_excel(
            r"C:\Users\mahes\OneDrive\Desktop\kcet\New folder\kcet_portal\portal\datawith branches.xlsx"
        )
        df.columns = df.columns.str.strip()
        return df
    except Exception as e:
        logger.error(f"Error loading college data: {e}")
        return pd.DataFrame()


def load_predictor_data():
    """Load predictor data from database"""
    try:
        queryset = predictor.objects.all().values()
        return pd.DataFrame(list(queryset))
    except Exception as e:
        logger.error(f"Error loading predictor data: {e}")
        return pd.DataFrame()


# Global data variables
df = load_college_data()
pred1st_data = load_predictor_data()

# Fallback order for categories
fallback_order = {
    '1R': ['cat_GM', 'cat_GMR', 'cat_1G', 'cat_1R', 'cat_1K'],
    '1K': ['cat_GM', 'cat_GMK', 'cat_1G', 'cat_1K', 'cat_1R'],
    '1G': ['cat_1G', 'cat_GM'],
    '2AR': ['cat_GM', 'cat_GMR', 'cat_2AG', 'cat_2AR', 'cat_2AK'],
    '2AK': ['cat_GM', 'cat_GMR', 'cat_2AG', 'cat_2AK', 'cat_2AR'],
    '2AG': ['cat_GM', 'cat_2AG'],
    '2BR': ['cat_GM', 'cat_GMR', 'cat_2BG', 'cat_2BR', 'cat_2BK'],
    '2BK': ['cat_GM', 'cat_GMR', 'cat_2BG', 'cat_2BK', 'cat_2BR'],
    '2BG': ['cat_2BG', 'cat_GM'],
    '3AR': ['cat_GM', 'cat_GMR', 'cat_3AG', 'cat_3AR', 'cat_3AK'],
    '3AK': ['cat_GM', 'cat_GMR', 'cat_3AG', 'cat_3AK', 'cat_3AR'],
    '3AG': ['cat_GM', 'cat_3AG'],
    '3BR': ['cat_GM', 'cat_GMR', 'cat_3BG', 'cat_3BR', 'cat_3BK'],
    '3BK': ['cat_GM', 'cat_GMK', 'cat_3BG', 'cat_3BK', 'cat_3BR'],
    '3BG': ['cat_GM', 'cat_3BG'],
    'STK': ['cat_GM', 'cat_GMR', 'cat_SCG', 'cat_SCK', 'cat_SCR'],
    'STR': ['cat_GM', 'cat_GMR', 'cat_SCG', 'cat_SCR', 'cat_SCK'],
    'STG': ['cat_GM', 'cat_STG'],
    'SCR': ['cat_GM', 'cat_GMR', 'cat_SCG', 'cat_SCR', 'cat_SCK'],
    'SCG': ['cat_GM', 'cat_SC'],
    'GM': ['cat_GM'],
    'GMK': ['cat_GM', 'cat_GMK'],
    'GMR': ['cat_GM', 'cat_GMR'],
}


# Core Views with Serializers
#@login_required
def home(request):
    """Home view with search functionality using serializers"""
    # Validate search parameters
    search_serializer = SearchSerializer(data=request.GET)
    query = ""
    search_results = []
    search_page = None
    
    if search_serializer.is_valid():
        query = search_serializer.validated_data.get('query', '').strip()
        page_number = search_serializer.validated_data.get('page', 1)
    else:
        query = request.GET.get('q', '').strip()
        page_number = request.GET.get('page', 1)

    # Perform search if query exists
    if query and not df.empty:
        try:
            # Create search masks
            college_mask = df['college_name'].astype(str).str.lower().str.contains(query.lower(), na=False)
            branch_mask = df['branchss'].astype(str).str.lower().str.contains(query.lower(), na=False)
            other_mask = df.apply(
                lambda row: any(
                    str(row[col]).lower().find(query.lower()) != -1 
                    for col in df.columns 
                    if col not in ['college_name', 'branchss']
                ), 
                axis=1
            )
            
            filtered_df = df[college_mask | branch_mask | other_mask]
            
            # Convert to structured results
            search_results = []
            for _, row in filtered_df.iterrows():
                result = {
                    "id": row.get("Sl.no", ""),
                    "college": row.get("college_name", "Unknown"),
                    "location": row.get("Location", "N/A").split('\n')[0],
                    "branches": row.get("branchss", "").replace('\n', ', '),
                    "fee": row.get("course_fee", "--"),
                    "placement": row.get("Placement", "--"),
                    "rating": row.get("userrating", "--"),
                    "accreditation": row.get("Accredation", "Not specified"),
                    "cutoff": row.get("KCET_Cutoff_Rank", "N/A")
                }
                search_results.append(result)
            
            # Pagination
            paginator = Paginator(search_results, 10)
            search_page = paginator.get_page(page_number)
            
        except Exception as e:
            logger.error(f"Search error: {e}")
            search_results = []
            search_page = None

    # Featured Colleges
    featured_colleges_data = []
    if not df.empty:
        try:
            # Clear existing and create new featured colleges
            FeaturedCollege.objects.all().delete()
            
            sampled_df = df.sample(n=min(5, len(df)))  # Show 5 featured colleges
            
            for _, row in sampled_df.iterrows():
                name = str(row.get('college_name', 'Unknown')).strip()
                location = str(row.get('Location', 'N/A')).split('\n')[0]
                branches = str(row.get('branchss', '')).replace('\n', ', ').strip()
                fee = str(row.get('course_fee', '--')).split('\n')[0].strip()
                placement = str(row.get('Placement', '--')).split('\n')[0].strip()
                rating = str(row.get('userrating', '--')).split('\n')[0].strip()
                accred = str(row.get('Accredation', 'Not specified')).strip()

                description = (
                    f"{name} is located in {location}. "
                    f"It offers programs in {branches}. "
                    f"The institution is approved by {accred}. "
                    f"The annual course fee is approximately {fee}. "
                    f"Placements offered include packages like {placement}, and the average user rating is {rating}."
                )

                FeaturedCollege.objects.create(name=name, description=description)

            featured_colleges_data = FeaturedCollege.objects.all()
            
        except Exception as e:
            logger.error(f"Error preparing featured colleges: {e}")

    # Get other models using serializers
    quick_links = QuickLink.objects.all()
    statistics = Statistic.objects.all()
    
    quick_links_serializer = QuickLinkSerializer(quick_links, many=True)
    statistics_serializer = StatisticSerializer(statistics, many=True)
    featured_serializer = FeaturedCollegeSerializer(featured_colleges_data, many=True)

    context = {
        'query': query,
        'search_results': search_results,
        'search_page': search_page,
        'quick_links': quick_links,
        'statistics': statistics,
        'featured_colleges_json': json.dumps(featured_serializer.data),
        'featured_colleges': featured_colleges_data,
    }

    return render(request, 'home.html', context)


def search_suggestions(request):
    """Search suggestions using serializer validation"""
    serializer = SearchSerializer(data=request.GET)
    suggestions = []

    if serializer.is_valid():
        query = serializer.validated_data['query']
        
        if query and not df.empty:
            try:
                search_columns = [
                    "College Rankings", "college_name", "Location", "Accredation", "Course_Offered",
                    "KCET_Cutoff_Rank", "Sl.no", "course_fee", "Placement", "userrating",
                    "college", "Best_Match", "branchss"
                ]
                
                suggestions_dict = {}
                
                for col in search_columns:
                    if col in df.columns:
                        matches = df[col][
                            df[col].astype(str).str.contains(query, case=False, na=False)
                        ].unique()
                        suggestions_dict[col] = list(matches)[:5]
                
                suggestions = [item for sublist in suggestions_dict.values() for item in sublist][:10]
                
            except Exception as e:
                logger.error(f"Suggestion error: {e}")

    return JsonResponse({"suggestions": suggestions})


def aboutus(request):
    return render(request, 'aboutus.html')


def contact_view(request):
    """Contact view using serializer validation"""
    if request.method == "POST":
        serializer = ContactFormSerializer(data=request.POST)
        if serializer.is_valid():
            ContactQuery.objects.create(**serializer.validated_data)
            return JsonResponse({
                "status": "success", 
                "message": "Message sent successfully!"
            })
        else:
            return JsonResponse({
                "status": "error", 
                "message": "All fields are required and must be valid."
            })

    return render(request, "contact.html")


# Cutoff Analyzer with Serializer
@login_required
def cutoff_analyzer(request):
    """Cutoff analyzer with serializer-based filtering"""
    # Validate filter parameters
    filter_serializer = CutoffFilterSerializer(data=request.GET)
    
    if filter_serializer.is_valid():
        validated_data = filter_serializer.validated_data
    else:
        validated_data = {}

    # Fetch data from database
    try:
        data = pd.DataFrame.from_records(cutoffrank.objects.all().values())
    except Exception as e:
        logger.error(f"Error fetching cutoff data: {e}")
        data = pd.DataFrame()

    # Extract filter parameters
    selected_branches = validated_data.get('branches', [])
    selected_college_types = validated_data.get('college_types', [])
    selected_categories = validated_data.get('categories', [])
    selected_rounds = validated_data.get('rounds', [])
    selected_years = validated_data.get('years', [])
    selected_streams = validated_data.get('streams', [])
    sort_by = validated_data.get('sort_by', '')
    order = validated_data.get('order', 'asc')

    # Fetch available options from data
    branches = sorted(data['branchss'].dropna().unique())
    college_types = sorted(data['CollegeType'].dropna().unique())
    streams = sorted(data['BRANCH'].dropna().unique())

    # Extract dynamic columns
    categories = sorted(set(
        col.split('_')[1] for col in data.columns 
        if col.count('_') >= 2 and not col.startswith('R_3BG_1gen23')  # Fix for your specific issue
    ))
    
    rounds = sorted(set(
        re.search(r"^[^_]+_[^_]+_([^_]+)gen", col).group(1)
        for col in data.columns if re.search(r"^[^_]+_[^_]+_([^_]+)gen", col)
    ))
    
    years = sorted(set(
        col[-2:] for col in data.columns 
        if col[-2:].isdigit() and len(col.split('_')) > 1
    ))

    # Apply filters
    filtered_data = data.copy()
    if selected_branches:
        filtered_data = filtered_data[filtered_data['branchss'].isin(selected_branches)]
    if selected_college_types:
        filtered_data = filtered_data[filtered_data['CollegeType'].isin(selected_college_types)]
    if selected_streams:
        filtered_data = filtered_data[filtered_data['BRANCH'].isin(selected_streams)]
    if selected_categories:
        category_columns = [
            col for col in filtered_data.columns 
            if any(cat in col for cat in selected_categories)
        ]
        filtered_data = filtered_data[['college_Namess', 'branchss'] + category_columns]
    if selected_rounds:
        round_columns = [
            col for col in filtered_data.columns 
            if any(f"_{r}gen" in col for r in selected_rounds)
        ]
        filtered_data = filtered_data[['college_Namess', 'branchss'] + round_columns]
    if selected_years:
        year_columns = [
            col for col in filtered_data.columns 
            if col.endswith(tuple(selected_years))
        ]
        filtered_data = filtered_data[['college_Namess', 'branchss'] + year_columns]

    # Apply sorting
    if sort_by and sort_by in filtered_data.columns:
        ascending = order == 'asc'
        try:
            filtered_data[sort_by] = pd.to_numeric(
                filtered_data[sort_by].replace('--', np.nan), 
                errors='coerce'
            )
            filtered_data = filtered_data.sort_values(
                by=sort_by, ascending=ascending, na_position='last'
            )
        except Exception as e:
            logger.error(f"Sorting error: {e}")
            filtered_data = filtered_data.sort_values(
                by=sort_by, ascending=ascending, na_position='last'
            )

    # Pagination
    paginator = Paginator(filtered_data.values.tolist(), 80)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Prepare context
    context = {
        'branches': branches,
        'college_types': college_types,
        'streams': streams,
        'categories': categories,
        'rounds': rounds,
        'years': years,
        'selected_branches': selected_branches,
        'selected_college_types': selected_college_types,
        'selected_streams': selected_streams,
        'selected_categories': selected_categories,
        'selected_rounds': selected_rounds,
        'selected_years': selected_years,
        'page_obj': page_obj,
        'column_names': list(filtered_data.columns),
        'sort_by': sort_by,
        'order': order,
        'base_query': request.GET.urlencode().replace('page=' + str(page_number), '').rstrip('&'),
    }

    return render(request, 'cutoff_analyzer.html', context)


# Seat Matrix with Serializer
@login_required
def seat_matrix(request):
    """Seat matrix view with serializer validation"""
    # Validate filter parameters
    filter_serializer = SeatMatrixFilterSerializer(data=request.GET)
    
    if filter_serializer.is_valid():
        validated_data = filter_serializer.validated_data
    else:
        validated_data = {}

    # Load data from Django model
    try:
        seat_data = pd.DataFrame.from_records(seatmatrix.objects.all().values())
    except Exception as e:
        logger.error(f"Error loading seat matrix data: {e}")
        seat_data = pd.DataFrame()

    # Fix column names
    if 'College Code' in seat_data.columns:
        seat_data.rename(columns={'College Code': 'College_Code'}, inplace=True)
    if 'College Name' in seat_data.columns:
        seat_data.rename(columns={'College Name': 'College_Name'}, inplace=True)

    # Validate required columns
    if 'Branch' not in seat_data.columns or 'College_Code' not in seat_data.columns:
        raise ValueError("Columns 'Branch' and 'College_Code' are required but not found.")

    # Extract dropdown options
    Branches = sorted(seat_data['Branch'].dropna().unique().tolist())
    College_Codes = sorted(seat_data['College_Code'].dropna().unique().tolist())

    # Get filters
    selected_branchess = validated_data.get('Branches', [])
    selected_College_Code = validated_data.get('CollegeCodes', [])

    # Filter data
    filtered_data = seat_data.copy()
    if selected_branchess:
        filtered_data = filtered_data[filtered_data['Branch'].isin(selected_branchess)]
    if selected_College_Code:
        filtered_data = filtered_data[filtered_data['College_Code'].isin(selected_College_Code)]

    # Prepare context
    context = {
        "Branches": Branches,
        "College_Codes": College_Codes,
        "selected_branchess": selected_branchess,
        "selected_College_Code": selected_College_Code,
        "filtered_data": filtered_data.to_dict(orient='records'),
    }

    return render(request, 'seat_matrix.html', context)


# Predictor Views with Serializers
def allocate_college(code_branches, rank, category):
    """Allocate college based on rank and category"""
    fallback_categories = fallback_order.get(category, [])

    for code_branch in code_branches:
        row = pred1st_data[pred1st_data['code_branch'] == code_branch]
        if row.empty:
            continue

        visited_categories = set()

        for current_category in fallback_categories:
            if current_category in visited_categories:
                continue

            visited_categories.add(current_category)
            column_name = f"{current_category}"

            if column_name in row.columns:
                cutoff_rank = row.iloc[0][column_name]
                if not pd.isna(cutoff_rank) and rank <= cutoff_rank:
                    return f"Allocated to {code_branch} under {current_category}."

    return "No allocation possible."


@login_required
def predictor_view(request):
    """Predictor view with serializer validation"""
    if request.method == 'POST':
        serializer = PredictorInputSerializer(data=request.POST)
        
        if serializer.is_valid():
            rank = serializer.validated_data['rank']
            category = serializer.validated_data['category']
            selected_branches = serializer.validated_data['code_branches']

            # Call allocation function
            result = allocate_college(selected_branches, rank, category)

            return render(request, 'predictor.html', {
                'result': result,
                'categories': list(fallback_order.keys()),
                'code_branches': pred1st_data['code_branch'].unique(),
                'rank': rank,
                'selected_category': category,
                'selected_branches': selected_branches
            })
        else:
            # Return form with errors
            return render(request, 'predictor.html', {
                'error': 'Please fill in all fields correctly.',
                'categories': list(fallback_order.keys()),
                'code_branches': pred1st_data['code_branch'].unique(),
                'rank': request.POST.get('rank', ''),
                'selected_category': request.POST.get('category', ''),
                'selected_branches': request.POST.getlist('code_branches')
            })

    # GET request - show empty form
    return render(request, 'predictor.html', {
        'categories': list(fallback_order.keys()),
        'code_branches': pred1st_data['code_branch'].unique(),
        'rank': '',
        'selected_category': '',
        'selected_branches': []
    })


# Additional predictor views (keep your existing implementations)
@login_required
def secondround(request):
    # Your existing implementation
    code_branches = sorted(pred1st_data['code_branch'].dropna().str.strip().unique())
    categories = sorted(set(col.split('_')[0] for col in pred1st_data.columns if '_' in col))

    context = {
        'code_branches': code_branches,
        'categories': categories,
        'selected_code_branches': [],
        'result': None,
    }

    if request.method == 'POST':
        # Your existing implementation
        pass

    return render(request, 'predictor.html', context)


def thirdround(request):
    return render(request, 'portal/thirdround.html')