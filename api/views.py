from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from base.models import Task
from .serializers import TaskSerializer


class TaskAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Task.objects.filter(user=request.user)

        search_query = request.query_params.get('search', None)

        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query)
            )

        complete_param = request.query_params.get('complete', None)
        if complete_param is not None:
            if complete_param.lower() == 'true':
                queryset = queryset.filter(complete=True)
            elif complete_param.lower() == 'false':
                queryset = queryset.filter(complete=False)


        serializer = TaskSerializer(queryset, many=True)

        return Response({
            "data": serializer.data
        })

    def post(self, request):
        serializer = TaskSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def put(self, request, pk):
        task = Task.objects.get(id=pk, user=request.user)

        serializer = TaskSerializer(task, data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        task = Task.objects.get(id=pk, user=request.user)

        task.delete()

        return Response(
            {"message": "Task deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )

    def patch(self, request, pk):
        task = Task.objects.get(id=pk, user=request.user)

        serializer = TaskSerializer(
            task,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Task Updated Successfully",
                "data": serializer.data
            })

        return Response(
            serializer.errors,
            status=400
        )
