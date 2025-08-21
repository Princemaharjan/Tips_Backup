from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from django.db import models
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Tip
from .serializers import TipSerializer, TipCreateSerializer

try:
    from django_filters.rest_framework import DjangoFilterBackend
    import django_filters
    HAS_DJANGO_FILTER = True
    
    class TipFilter(django_filters.FilterSet):
        """Filter for tips"""
        title = django_filters.CharFilter(lookup_expr='icontains')
        content = django_filters.CharFilter(lookup_expr='icontains')
        is_active = django_filters.BooleanFilter()

        class Meta:
            model = Tip
            fields = ['title', 'content', 'is_active']
            
except ImportError:
    HAS_DJANGO_FILTER = False
    DjangoFilterBackend = None
    TipFilter = None


class TipListCreateView(generics.ListCreateAPIView):
    """
    List all tips or create a new tip
    GET /api/tips/ - List all active tips
    POST /api/tips/ - Create a new tip
    """
    queryset = Tip.objects.filter(is_active=True)
    serializer_class = TipSerializer
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at', 'title']
    ordering = ['-created_at']
    
    def get_filter_backends(self):
        backends = [SearchFilter, OrderingFilter]
        if HAS_DJANGO_FILTER and DjangoFilterBackend:
            backends.insert(0, DjangoFilterBackend)
        return backends
    
    filter_backends = property(get_filter_backends)
    
    def get_filterset_class(self):
        if HAS_DJANGO_FILTER:
            return TipFilter
        return None
    
    filterset_class = property(get_filterset_class)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return TipCreateSerializer
        return TipSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tip = serializer.save()
        
        # Return the created tip with full details
        response_serializer = TipSerializer(tip)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class TipDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update or delete a tip
    GET /api/tips/{id}/ - Get a specific tip
    PUT /api/tips/{id}/ - Update a specific tip
    DELETE /api/tips/{id}/ - Delete a specific tip
    """
    queryset = Tip.objects.all()
    serializer_class = TipSerializer

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return TipCreateSerializer
        return TipSerializer

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        tip = serializer.save()
        
        # Return the updated tip with full details
        response_serializer = TipSerializer(tip)
        return Response(response_serializer.data)


@api_view(['GET'])
def health_stats(request):
    """
    Get health statistics
    GET /api/stats/
    """
    total_tips = Tip.objects.filter(is_active=True).count()
    
    return Response({
        'total_tips': total_tips,
    })
