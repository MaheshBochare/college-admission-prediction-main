# api_views.py (new file)
from grpc import services
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
import pandas as pd
import time

from .models import (
    DatasetUpload, CollegeCutoff, cutoffrank, College_data, 
    seatmatrix, predictor, FeaturedCollege, QuickLink, 
    Statistic, ContactQuery, ApprovedGmail
)
from .serializers import (
    DatasetUploadSerializer, CollegeCutoffSerializer, CutoffRankSerializer,
    CollegeDataSerializer, SeatMatrixSerializer, PredictorSerializer,
    FeaturedCollegeSerializer, QuickLinkSerializer, StatisticSerializer,
    ContactQuerySerializer, ApprovedGmailSerializer,
    SearchQuerySerializer, SearchResponseSerializer, PredictorInputSerializer,
    CutoffFilterSerializer, SeatMatrixFilterSerializer
)
from .services import CollegeSearchService

# Custom Pagination
class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100

class LargePagination(PageNumberPagination):
    page_size = 100
    page_size_query_param = 'page_size'
    max_page_size = 500

# ViewSets
class DatasetUploadViewSet(viewsets.ModelViewSet):
    queryset = DatasetUpload.objects.all().order_by('-uploaded_at')
    serializer_class = DatasetUploadSerializer
    pagination_class = StandardPagination
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['round_type', 'year']
    search_fields = ['file', 'round_type']
    ordering_fields = ['uploaded_at']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]

    @action(detail=True, methods=['post'])
    def process_file(self, request, pk=None):
        """Process uploaded dataset file"""
        instance = self.get_object()
        # Add your file processing logic here
        return Response({
            'status': 'Processing started',
            'file': instance.file.name,
            'message': 'File is being processed'
        }, status=status.HTTP_202_ACCEPTED)


class CollegeCutoffViewSet(viewsets.ModelViewSet):
    queryset = CollegeCutoff.objects.all()
    serializer_class = CollegeCutoffSerializer
    pagination_class = StandardPagination
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['college_code', 'branch', 'category', 'round', 'year', 'location']
    search_fields = ['collegename', 'branch', 'category', 'location']
    ordering_fields = ['collegename', 'cutoff', 'year', 'round']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Custom filtering
        college_name = self.request.query_params.get('college_name')
        min_cutoff = self.request.query_params.get('min_cutoff')
        max_cutoff = self.request.query_params.get('max_cutoff')
        
        if college_name:
            queryset = queryset.filter(collegename__icontains=college_name)
        if min_cutoff:
            queryset = queryset.filter(cutoff__gte=min_cutoff)
        if max_cutoff:
            queryset = queryset.filter(cutoff__lte=max_cutoff)
            
        return queryset

    @action(detail=False, methods=['get'])
    def by_college(self, request):
        """Get cutoffs by college code"""
        college_code = request.query_params.get('college_code')
        if not college_code:
            return Response(
                {'error': 'college_code parameter is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cutoffs = self.get_queryset().filter(college_code=college_code)
        page = self.paginate_queryset(cutoffs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(cutoffs, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get cutoff statistics"""
        total_records = self.get_queryset().count()
        colleges_count = self.get_queryset().values('college_code').distinct().count()
        categories_count = self.get_queryset().values('category').distinct().count()
        
        return Response({
            'total_records': total_records,
            'unique_colleges': colleges_count,
            'unique_categories': categories_count
        })


class CutoffRankViewSet(viewsets.ModelViewSet):
    queryset = cutoffrank.objects.all()
    serializer_class = CutoffRankSerializer
    pagination_class = LargePagination
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['College_code', 'CollegeType', 'Location']
    search_fields = ['college_Namess', 'branchss', 'Location', 'CollegeType']
    ordering_fields = ['college_Namess', 'branchss']

    @action(detail=False, methods=['get'])
    def by_college_branch(self, request):
        """Get cutoff ranks by college and branch"""
        college_code = request.query_params.get('college_code')
        branch = request.query_params.get('branch')
        
        if not college_code or not branch:
            return Response(
                {'error': 'Both college_code and branch parameters are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        queryset = self.get_queryset().filter(
            College_code=college_code,
            branchss__icontains=branch
        )
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def available_categories(self, request):
        """Get available category fields"""
        # Extract category fields from column names
        category_fields = []
        if self.queryset.exists():
            first_obj = self.queryset.first()
            for field_name in dir(first_obj):
                if not field_name.startswith('_') and not field_name in ['id', 'College_code', 'college_Namess', 'branchss']:
                    category_fields.append(field_name)
        
        return Response({'categories': sorted(category_fields)})


class CollegeDataViewSet(viewsets.ModelViewSet):
    queryset = College_data.objects.all()
    serializer_class = CollegeDataSerializer
    pagination_class = StandardPagination
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['College_code', 'Location', 'Accredation', 'Course_Offered']
    search_fields = ['college_name', 'Location', 'branchss', 'Course_Offered']
    ordering_fields = ['college_name', 'KCET_Cutoff_Rank', 'course_fee', 'userrating']

    @action(detail=True, methods=['get'])
    def cutoffs(self, request, pk=None):
        """Get cutoff ranks for a specific college"""
        college = self.get_object()
        cutoffs = cutoffrank.objects.filter(College_code=college.College_code)
        serializer = CutoffRankSerializer(cutoffs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def seat_matrix(self, request, pk=None):
        """Get seat matrix for a specific college"""
        college = self.get_object()
        seat_data = seatmatrix.objects.filter(College_Code=college.College_code)
        serializer = SeatMatrixSerializer(seat_data, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def search_colleges(self, request):
        """Advanced college search"""
        queryset = self.get_queryset()
        
        # Extract filters
        name = request.query_params.get('name')
        location = request.query_params.get('location')
        min_fee = request.query_params.get('min_fee')
        max_fee = request.query_params.get('max_fee')
        min_rank = request.query_params.get('min_rank')
        max_rank = request.query_params.get('max_rank')
        branch = request.query_params.get('branch')
        
        if name:
            queryset = queryset.filter(college_name__icontains=name)
        if location:
            queryset = queryset.filter(Location__icontains=location)
        if min_fee:
            queryset = queryset.filter(course_fee__gte=min_fee)
        if max_fee:
            queryset = queryset.filter(course_fee__lte=max_fee)
        if min_rank:
            queryset = queryset.filter(KCET_Cutoff_Rank__gte=min_rank)
        if max_rank:
            queryset = queryset.filter(KCET_Cutoff_Rank__lte=max_rank)
        if branch:
            queryset = queryset.filter(branchss__icontains=branch)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def top_colleges(self, request):
        """Get top colleges by ranking or rating"""
        limit = int(request.query_params.get('limit', 10))
        by = request.query_params.get('by', 'rating')  # 'rating' or 'rank'
        
        if by == 'rank':
            queryset = self.get_queryset().filter(
                KCET_Cutoff_Rank__isnull=False
            ).order_by('KCET_Cutoff_Rank')[:limit]
        else:
            queryset = self.get_queryset().filter(
                userrating__isnull=False
            ).order_by('-userrating')[:limit]
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class SeatMatrixViewSet(viewsets.ModelViewSet):
    queryset = seatmatrix.objects.all()
    serializer_class = SeatMatrixSerializer
    pagination_class = StandardPagination
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['College_Code', 'Branch', 'collegename']
    search_fields = ['collegename', 'Branch', 'College_Code']
    ordering_fields = ['collegename', 'Branch', 'TOTAL']

    @action(detail=False, methods=['get'])
    def by_college(self, request):
        """Get seat matrix for a specific college"""
        college_code = request.query_params.get('college_code')
        if not college_code:
            return Response(
                {'error': 'college_code parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        seats = self.get_queryset().filter(College_Code=college_code)
        serializer = self.get_serializer(seats, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def available_seats(self, request):
        """Get colleges with available seats"""
        min_seats = int(request.query_params.get('min_seats', 1))
        queryset = self.get_queryset().filter(TOTAL__gte=min_seats)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class SearchViewSet(viewsets.ViewSet):
    """ViewSet for search functionality"""
    permission_classes = [AllowAny]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Load data and initialize search service
        try:
            df = pd.read_excel(
                r"C:\Users\mahes\OneDrive\Desktop\kcet\New folder\kcet_portal\portal\datawith branches.xlsx"
            )
            df.columns = df.columns.str.strip()
            self.search_service = CollegeSearchService(df)
        except Exception as e:
            print(f"Error loading search data: {e}")
            self.search_service = None

    @action(detail=False, methods=['get'])
    def suggestions(self, request):
        """Get search suggestions"""
        query = request.query_params.get('q', '').strip()
        limit = int(request.query_params.get('limit', 10))
        
        if not query or not self.search_service:
            return Response({'suggestions': []})
        
        suggestions = self.search_service.get_search_suggestions(query, limit)
        return Response({
            'query': query,
            'suggestions': suggestions,
            'total_suggestions': len(suggestions)
        })

    @action(detail=False, methods=['get'])
    def colleges(self, request):
        """Search colleges with advanced filtering"""
        serializer = SearchQuerySerializer(data=request.query_params)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        if not self.search_service:
            return Response({'error': 'Search service not available'}, 
                          status=status.HTTP_503_SERVICE_UNAVAILABLE)
        
        validated_data = serializer.validated_data
        query = validated_data['query']
        search_type = validated_data['search_type']
        sort_by = validated_data['sort_by']
        sort_order = validated_data['sort_order']
        
        # Perform search
        search_results, total_results, execution_time = self.search_service.search_colleges(
            query=query,
            search_type=search_type,
            sort_by=sort_by,
            sort_order=sort_order
        )
        
        # Paginate results
        page_size = validated_data['page_size']
        page_number = validated_data['page']
        
        paginator = PageNumberPagination()
        paginator.page_size = page_size
        paginated_results = paginator.paginate_queryset(search_results, request)
        
        response_data = {
            'query': query,
            'total_results': total_results,
            'page': page_number,
            'page_size': page_size,
            'total_pages': (total_results + page_size - 1) // page_size,
            'results': paginated_results,
            'search_type': search_type,
            'execution_time': round(execution_time, 3)
        }
        
        response_serializer = SearchResponseSerializer(response_data)
        return Response(response_serializer.data)


class PredictorViewSet(viewsets.ViewSet):
    """ViewSet for college prediction functionality"""
    permission_classes = [IsAuthenticated]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Load predictor data
        try:
            queryset = predictor.objects.all().values()
            self.pred1st_data = pd.DataFrame(list(queryset))
        except Exception as e:
            print(f"Error loading predictor data: {e}")
            self.pred1st_data = pd.DataFrame()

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

    def _allocate_college(self, code_branches, rank, category):
        """Allocate college based on rank and category"""
        fallback_categories = self.fallback_order.get(category, [])

        for code_branch in code_branches:
            row = self.pred1st_data[self.pred1st_data['code_branch'] == code_branch]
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
                        return {
                            'allocated': True,
                            'college_branch': code_branch,
                            'category': current_category,
                            'cutoff_rank': int(cutoff_rank),
                            'message': f"Allocated to {code_branch} under {current_category}"
                        }

        return {
            'allocated': False,
            'message': "No allocation possible for the given rank and category"
        }

    @action(detail=False, methods=['post'])
    def predict(self, request):
        """Predict college allocation"""
        serializer = PredictorInputSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        if self.pred1st_data.empty:
            return Response(
                {'error': 'Predictor data not available'}, 
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        validated_data = serializer.validated_data
        rank = validated_data['rank']
        category = validated_data['category']
        code_branches = validated_data['code_branches']
        
        # Perform allocation
        result = self._allocate_college(code_branches, rank, category)
        
        return Response(result)

    @action(detail=False, methods=['get'])
    def available_branches(self, request):
        """Get available branches for prediction"""
        if self.pred1st_data.empty:
            return Response({'branches': []})
        
        branches = sorted(self.pred1st_data['code_branch'].dropna().unique().tolist())
        return Response({'branches': branches})

    @action(detail=False, methods=['get'])
    def available_categories(self, request):
        """Get available categories for prediction"""
        categories = list(self.fallback_order.keys())
        return Response({'categories': categories})


class FeaturedCollegeViewSet(viewsets.ModelViewSet):
    queryset = FeaturedCollege.objects.all()
    serializer_class = FeaturedCollegeSerializer
    permission_classes = [AllowAny]
    pagination_class = StandardPagination

    @action(detail=False, methods=['get'])
    def random(self, request):
        """Get random featured colleges"""
        count = int(request.query_params.get('count', 5))
        featured_colleges = self.get_queryset().order_by('?')[:count]
        serializer = self.get_serializer(featured_colleges, many=True)
        return Response(serializer.data)


class ContactQueryViewSet(viewsets.ModelViewSet):
    queryset = ContactQuery.objects.all().order_by('-created_at')
    serializer_class = ContactQuerySerializer
    permission_classes = [AllowAny]
    
    def get_permissions(self):
        if self.action in ['create']:
            return [AllowAny()]
        return [IsAdminUser()]

    def create(self, request, *args, **kwargs):
        """Create a new contact query"""
        return super().create(request, *args, **kwargs)


class AnalyticsViewSet(viewsets.ViewSet):
    """ViewSet for analytics and statistics"""
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def overview(self, request):
        """Get overall system statistics"""
        total_colleges = College_data.objects.count()
        total_cutoff_records = cutoffrank.objects.count()
        total_seat_records = seatmatrix.objects.count()
        total_contact_queries = ContactQuery.objects.count()
        
        # College type distribution
        college_types = CollegeCutoff.objects.values('CollegeType').annotate(
            count=CollegeCutoff.Count('CollegeType')
        )
        
        # Location distribution
        locations = College_data.objects.values('Location').annotate(
            count=CollegeCutoff.Count('Location')
        ).order_by('-count')[:10]
        
        return Response({
            'total_colleges': total_colleges,
            'total_cutoff_records': total_cutoff_records,
            'total_seat_records': total_seat_records,
            'total_contact_queries': total_contact_queries,
            'college_type_distribution': list(college_types),
            'top_locations': list(locations)
        })