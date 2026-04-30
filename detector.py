from transformers import pipeline
import re

# Carga el modelo (solo la primera vez tarda, después queda en caché)
clasificador = pipeline('text-classification',
                        model='distilbert-base-uncased-finetuned-sst-2-english')

def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'http\S+', '', texto)
    texto = re.sub(r'[^a-zA-Z0-9\s]', '', texto)
    return texto.strip()

def detectar_contenido_lesivo(texto):
    resultado = clasificador(limpiar_texto(texto))[0]
    etiqueta = resultado['label']
    confianza = round(resultado['score'] * 100, 2)

    if etiqueta == 'NEGATIVE' and confianza > 70:
        clasificacion = '⚠ CONTENIDO LESIVO DETECTADO'
    else:
        clasificacion = '✓ CONTENIDO NEUTRAL'

    return {
        'texto': texto,
        'clasificacion': clasificacion,
        'confianza': f'{confianza}%'
    }

# Pruebas directas
if __name__ == '__main__':
    textos = [
        'Eres un incompetente y un fraude',
        'El senador robo fondos sin ninguna prueba',
        'Buen trabajo en el proyecto, lo hiciste muy bien'
    ]
    for t in textos:
        r = detectar_contenido_lesivo(t)
        print(f"\nTexto: {r['texto']}")
        print(f"Resultado: {r['clasificacion']}")
        print(f"Confianza: {r['confianza']}")