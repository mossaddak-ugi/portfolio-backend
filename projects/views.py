from rest_framework import generics, status
from rest_framework.response import Response

from .models import Project
from .serializers import ProjectSerializer


class ProjectListView(generics.ListAPIView):
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return (
            Project.objects.filter(status="show")
            .select_related("category")
            .prefetch_related("images")
        )

    def list(self, request, *args, **kwargs):
        # Get the standard paginated response
        response = super().list(request, *args, **kwargs)

        # Modify the response to include success and status_code
        if hasattr(response.data, "get") and "results" in response.data:
            # Paginated response
            response_data = {
                "success": True,
                "status_code": status.HTTP_200_OK,
                "count": response.data["count"],
                "next": response.data["next"],
                "previous": response.data["previous"],
                "data": response.data["results"],
            }
        else:
            # Non-paginated response
            response_data = {
                "success": True,
                "status_code": status.HTTP_200_OK,
                "count": len(response.data),
                "data": response.data,
            }

        return Response(response_data, status=status.HTTP_200_OK)
