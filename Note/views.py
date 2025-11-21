from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Notes
from .serializers import NoteSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
import markdown


class NoteListCreateView(APIView):
    def get(aelf,request):
        note=Notes.objects.all()
        serializer=NoteSerializer(note,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            markdown_content = serializer.validated_data.get('markdown_content')
            html_content = markdown.markdown(markdown_content)
            serializer.save(html_content=html_content)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self,request,pk):
        note=get_object_or_404(Notes,pk=pk)
        serializer=NoteSerializer(note,data=request.data)
        if serializer.is_valid():
            markdown_content=serializer.validated_data['markdown_content']
            html_content = markdown.markdown(markdown_content)
            serializer.save(html_content=html_content) 
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        note = get_object_or_404(Notes, pk=pk)
        note.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
     
    

    