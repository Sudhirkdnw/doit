from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def voice_input(request):
    try:
        audio_file = request.FILES.get('file')

        if not audio_file:
            return Response({"error": "No audio file received"}, status=400)

        print("Audio received:", audio_file.name)

        # 🔥 अभी dummy text (no crash)
        text = "Set reminder at 7 AM for gym"

        return Response({"text": text})

    except Exception as e:
        print("ERROR:", str(e))
        return Response({"error": str(e)}, status=500)