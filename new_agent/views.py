from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Agent
from .serializers import AgentSerializer

# ---------- CREATE (POST) ----------
@api_view(['POST'])
def create_agent(request):
    serializer = AgentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------- READ ALL (GET) ----------
@api_view(['GET'])
def get_all_agents(request):
    agents = Agent.objects.all()
    serializer = AgentSerializer(agents, many=True)
    return Response(serializer.data)


# ---------- READ SINGLE (GET by ID) ----------
@api_view(['GET'])
def get_agent_by_id(request, pk):
    try:
        agent = Agent.objects.get(pk=pk)
    except Agent.DoesNotExist:
        return Response({"error": "Agent not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = AgentSerializer(agent)
    return Response(serializer.data)


# ---------- UPDATE FULL (PUT) ----------
@api_view(['PUT'])
def update_agent(request, pk):
    try:
        agent = Agent.objects.get(pk=pk)
    except Agent.DoesNotExist:
        return Response({"error": "Agent not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = AgentSerializer(agent, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------- UPDATE PARTIAL (PATCH) ----------
@api_view(['PATCH'])
def partial_update_agent(request, pk):
    try:
        agent = Agent.objects.get(pk=pk)
    except Agent.DoesNotExist:
        return Response({"error": "Agent not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = AgentSerializer(agent, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------- DELETE (DELETE) ----------
@api_view(['DELETE'])
def delete_agent(request, pk):
    try:
        agent = Agent.objects.get(pk=pk)
    except Agent.DoesNotExist:
        return Response({"error": "Agent not found"}, status=status.HTTP_404_NOT_FOUND)
    agent.delete()
    return Response({"message": "Agent deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

