import os
import re
import shutil

# --- CONFIGURACIÓN DE RUTAS ---
SOURCE_FILE = "/Users/fraineri/Documents/Notes/Home/Concepts/Travel Concept - Southeast Asia Trip.md"
NOTES_DIR = "/Users/fraineri/Documents/Notes/Home/Notes/"
DEST_DIR = "/Users/fraineri/Documents/Code/Projects/travel-guide/"

class ObsidianExporter:
    def __init__(self, source_file, notes_dir, dest_dir):
        self.source_file = source_file
        self.notes_dir = notes_dir
        self.dest_dir = dest_dir
        self.processed_files = set()  # Para evitar bucles infinitos
        self.link_pattern = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')

    def get_full_filename(self, link):
        """Añade .md si no tiene extensión."""
        if link.endswith(('.md', '.png', '.jpg', '.jpeg', '.pdf', '.gif')):
            return link
        return f"{link}.md"

    def process_file(self, file_path):
        filename = os.path.basename(file_path)
        
        # Si ya lo procesamos, saltar para evitar bucle infinito
        if filename in self.processed_files:
            return
        
        if not os.path.exists(file_path):
            print(f"  ⚠️ No se encontró: {filename}")
            return

        # 1. Marcar como procesado y copiar
        self.processed_files.add(filename)
        shutil.copy(file_path, self.dest_dir)
        print(f"  -> Copiado: {filename}")

        # 2. Si es un archivo .md, buscar más links dentro
        if filename.endswith('.md'):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                links = self.link_pattern.findall(content)
                for link in links:
                    next_filename = self.get_full_filename(link)
                    next_path = os.path.join(self.notes_dir, next_filename)
                    # Llamada recursiva
                    self.process_file(next_path)
            except Exception as e:
                print(f"  ❌ Error leyendo {filename}: {e}")

    def run(self):
        if not os.path.exists(self.dest_dir):
            os.makedirs(self.dest_dir)
            print(f"✅ Carpeta de destino creada: {self.dest_dir}")

        print(f"🚀 Iniciando exportación recursiva desde: {os.path.basename(self.source_file)}")
        self.process_file(self.source_file)
        print(f"\n✨ Proceso finalizado. Total de archivos únicos copiados: {len(self.processed_files)}")

if __name__ == "__main__":
    exporter = ObsidianExporter(SOURCE_FILE, NOTES_DIR, DEST_DIR)
    exporter.run()