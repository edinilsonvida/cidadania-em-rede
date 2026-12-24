"""Gera materiais/cidadania-em-rede-materiais.zip com todos os PDFs e PNGs da pasta materiais.

Uso, a partir da raiz do projeto:
    python ferramentas/gerar_zip.py

Os vídeos (MP4) ficam de fora para o arquivo continuar leve.
Depois de rodar, atualize o tamanho do ZIP mostrado no index.html (procure por "ZIP,").
"""
import glob
import os
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, "materiais")
SAIDA = os.path.join(PASTA, "cidadania-em-rede-materiais.zip")

arquivos = sorted(glob.glob(os.path.join(PASTA, "*.pdf")) + glob.glob(os.path.join(PASTA, "*.png")))
with zipfile.ZipFile(SAIDA, "w", zipfile.ZIP_DEFLATED) as z:
    for caminho in arquivos:
        z.write(caminho, "cidadania-em-rede/" + os.path.basename(caminho))

tamanho = os.path.getsize(SAIDA) / (1024 * 1024)
print(f"{len(arquivos)} arquivos, {tamanho:.1f} MB: {SAIDA}")
