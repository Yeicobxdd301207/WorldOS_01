  GNU nano 7.2                                                                  Novo buffer *                                                                          
# Script para crear WorldOS.zip con todo el contenido del SO
import os
import zipfile

# Ruta donde está el contenido de WorldOS
source_dir = 'WorldOS'
zip_name = 'WorldOS.zip'

# Crear el ZIP
with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            filepath = os.path.join(root, file)
            arcname = os.path.relpath(filepath, start=source_dir)
            zipf.write(filepath, arcname)

print(f'{zip_name} creado con éxito!')
















^G Axuda        ^O Gravar       ^W ¿U-lo?       ^K Cortar       ^T Executar     ^C Posición     M-U Desfacer    M-A Fixar marca M-] Ó delimitadoM-Q Anterior
^X Saír         ^R Ler Fich     ^\ Substituir   ^U Pegar        ^J Xustificar   ^/ Ir á liña    M-E Refacer     M-6 Copiar      ^Q ¿Onde estaba?M-W Seguinte
