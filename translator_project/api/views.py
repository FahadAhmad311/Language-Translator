from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Translation
from .serializers import TranslationSerializer
from .utils import translate_text
import traceback

@api_view(['GET', 'POST'])
def translate_api(request):
    if request.method == 'POST':
        text = request.data.get('text')
        language = request.data.get('language')

        if not text or not language:
            return Response({'error': 'text and language fields are required'}, status=400)

        try:
            translated = translate_text(text, language)
            translation = Translation.objects.create(
                source_text=text,
                target_language=language,
                translated_text=translated
            )
            serializer = TranslationSerializer(translation)
            return Response(serializer.data)
        except Exception as e:
            traceback.print_exc()
            return Response({'error': str(e)}, status=500)

    elif request.method == 'GET':
        translations = Translation.objects.all().order_by('-id')
        serializer = TranslationSerializer(translations, many=True)
        return Response(serializer.data)
