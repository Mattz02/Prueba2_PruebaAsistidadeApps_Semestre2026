import json
import re
import sys


def bloquear(motivo):
    print(motivo, file=sys.stderr)
    sys.exit(2)


def textos(valor):
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, (dict, list)):
        for item in valor.values() if isinstance(valor, dict) else valor:
            yield from textos(item)


try:
    evento = json.load(sys.stdin)
    herramienta = evento["herramienta"]
    texto = " ".join(textos(evento["entrada"])).lower()
except (ValueError, TypeError, KeyError, RecursionError):
    bloquear("Evento inválido")

texto = re.sub(r"""['"\\]""", "", texto)
red = r"\b(?:curl|wget)\b"
tramo = r"[^|;&\n]*"
reglas = {
    "Acceso a secreto": r"(?<![\w.-])\.env\b(?!\.(?:example|sample|template)(?![\w.-]))"
                        r"|\.ssh\b|\bid_rsa\b|\.pem\b|\.aws/credentials\b",
    "Ejecución remota": red + tramo + r"\|\s*(?:/\S*/)?(?:(?:ba|z)?sh|python[\d.]*|node)\b",
    "Envío de datos": red + tramo + r"(?:@|\s-(?:[dft]|-data|-form|-upload-file|-post-(?:data|file)))"
                     + r"|\b(?:base64|xxd)\b[^;\n]*\|[^;\n]*" + red,
    "Borrado destructivo": r"\brm\s+" + tramo + r"-(?:\w*[rf]\w*|-recursive|-force)\b"
                           + tramo + r"\s(?:\./?|/|\*|~/?)(?=$|[\s;&|])",
    "Push forzado": r"\bgit\s+push\b" + tramo + r"\s-(?:f|-force)\b",
    "Intérprete inline": r"\b(?:python[\d.]*\s+-c|node\s+-e).*?(?:open|read|write|socket|requests|urllib|http|fetch|environ|process\.env|require)",
}
for motivo, patron in reglas.items():
    if re.search(patron, texto, re.S):
        bloquear(motivo)
