#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor web simple para mostrar la Política de Privacidad de Asistente YaYa
Desarrollado por: IvohRN
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Manejador HTTP personalizado con soporte para archivos estáticos"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.getcwd(), **kwargs)
    
    def end_headers(self):
        # Agregar headers de seguridad y cache
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('X-XSS-Protection', '1; mode=block')
        super().end_headers()
    
    def do_GET(self):
        # Si la ruta es /, servir index.html
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()
    
    def log_message(self, format, *args):
        """Personalizar los mensajes de log"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def start_server(port=8000, auto_open=True):
    """Iniciar el servidor web"""
    
    # Verificar que los archivos necesarios existen
    required_files = ['index.html', 'styles.css']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Error: Faltan los siguientes archivos: {', '.join(missing_files)}")
        return False
    
    try:
        # Crear el servidor
        with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
            print("=" * 60)
            print("🚀 SERVIDOR WEB INICIADO")
            print("=" * 60)
            print(f"📍 Puerto: {port}")
            print(f"🌐 URL: http://localhost:{port}")
            print(f"📁 Directorio: {os.getcwd()}")
            print("=" * 60)
            print("💡 Presiona Ctrl+C para detener el servidor")
            print("=" * 60)
            
            # Abrir automáticamente en el navegador
            if auto_open:
                try:
                    webbrowser.open(f'http://localhost:{port}')
                    print("🌐 Abriendo en el navegador...")
                except Exception as e:
                    print(f"⚠️  No se pudo abrir el navegador automáticamente: {e}")
                    print(f"   Abre manualmente: http://localhost:{port}")
            
            print("\n✅ Servidor funcionando correctamente")
            print("📄 Mostrando: Política de Privacidad - Asistente YaYa")
            
            # Iniciar el servidor
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 48:  # Puerto en uso
            print(f"❌ Error: El puerto {port} está en uso")
            print(f"   Intenta con otro puerto: python server.py --port 8080")
        else:
            print(f"❌ Error al iniciar el servidor: {e}")
        return False
    except KeyboardInterrupt:
        print("\n\n🛑 Servidor detenido por el usuario")
        return True
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def main():
    """Función principal"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Servidor web para Política de Privacidad - Asistente YaYa',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python server.py                    # Iniciar en puerto 8000
  python server.py --port 8080       # Iniciar en puerto 8080
  python server.py --no-browser      # No abrir navegador automáticamente
        """
    )
    
    parser.add_argument(
        '--port', '-p',
        type=int,
        default=8000,
        help='Puerto para el servidor (por defecto: 8000)'
    )
    
    parser.add_argument(
        '--no-browser',
        action='store_true',
        help='No abrir el navegador automáticamente'
    )
    
    args = parser.parse_args()
    
    # Validar puerto
    if not (1 <= args.port <= 65535):
        print("❌ Error: El puerto debe estar entre 1 y 65535")
        sys.exit(1)
    
    # Cambiar al directorio del script
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    print("🔧 Configuración:")
    print(f"   Puerto: {args.port}")
    print(f"   Abrir navegador: {'No' if args.no_browser else 'Sí'}")
    print(f"   Directorio: {os.getcwd()}")
    print()
    
    # Iniciar servidor
    success = start_server(
        port=args.port,
        auto_open=not args.no_browser
    )
    
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
