from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import complaintserializer
from rest_framework.decorators import api_view#,parser_classes
from .models import Complaint
from .utils import predict_image_category,predict_text_category,combine_predictions
#from rest_framework.parsers import MultiPartParser, FormParser
@api_view(['POST'])
#@parser_classes([MultiPartParser,FormParser])
def CreateComplaint(request):
    serializer = complaintserializer(data=request.data)
    if serializer.is_valid():
        complaint = serializer.save()
        
        # Predict category from text and image
        text_pred, text_conf = predict_text_category(complaint.description or "")
        image_pred, image_conf = predict_image_category(complaint.photo)
        
        # Combine predictions
        final_pred, confidence = combine_predictions(text_pred, text_conf, image_pred, image_conf)
        complaint.predicted_category = final_pred
        complaint.confidence_score = confidence
        
        # Auto-suggest solution if confidence high
        if confidence >= 0.8:
            complaint.solution = f"Suggested solution for {final_pred}"
            complaint.status = 'RESOLVED'
        
        complaint.save()
        
        return Response({
            "message": "Complaint submitted successfully",
            "complaint_id": complaint.id,
            "predicted_category": final_pred,
            "confidence_score": confidence,
            "auto_solution": complaint.solution if complaint.solution else None
        }, status=201)
    
    return Response(serializer.errors, status=400)
@api_view(['PATCH'])
def resolve_complaint(request, id):
    try:
        complaint = Complaint.objects.get(id=id)
    except Complaint.DoesNotExist:
        return Response(
            {"error": "Complaint not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.data.get("status") == "RESOLVED" and not request.data.get("solution"):
        return Response(
            {"error": "Solution is required to resolve a complaint"},
            status=status.HTTP_400_BAD_REQUEST
        )
    serializer = complaintserializer(
        complaint,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Complaint updated successfully"}
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['GET'])
def list_complaint(request):
    try:
        complaints=Complaint.objects.all()
    except complaints.DoesNotExist:
        return Response(
            {"error": "Complaint not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer=complaintserializer(complaints,many=True)
    return Response(serializer.data)
@api_view(['GET'])
def pending_complaints(request):
    complaints = Complaint.objects.filter(status='PENDING')
    serializer = complaintserializer(complaints, many=True)
    return Response(serializer.data)


# Create your views here.
