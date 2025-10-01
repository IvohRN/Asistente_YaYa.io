# 📋 Política de Privacidad - Asistente YaYa

Una página web elegante y profesional para mostrar la política de privacidad de la aplicación móvil "Asistente YaYa" desarrollada por IvohRN.

## 🚀 Características

- **Diseño Responsivo**: Se adapta perfectamente a dispositivos móviles, tablets y escritorio
- **Interfaz Moderna**: Diseño limpio y profesional con gradientes y animaciones sutiles
- **Accesibilidad**: Cumple con estándares de accesibilidad web
- **SEO Optimizado**: Estructura HTML semántica para mejor indexación
- **Servidor Python**: Incluye servidor web simple para desarrollo local

## 📁 Estructura del Proyecto

```
page-YaYa/
├── index.html          # Página principal con la política de privacidad
├── styles.css          # Estilos CSS modernos y responsivos
├── server.py           # Servidor web Python
└── README.md           # Este archivo
```

## 🛠️ Instalación y Uso

### Opción 1: Servidor Python (Recomendado)

1. **Requisitos**:
   - Python 3.6 o superior
   - No se requieren dependencias adicionales

2. **Ejecutar el servidor**:
   ```bash
   # Iniciar en puerto por defecto (8000)
   python server.py
   
   # Iniciar en puerto específico
   python server.py --port 8080
   
   # No abrir navegador automáticamente
   python server.py --no-browser
   ```

3. **Acceder a la página**:
   - El servidor abrirá automáticamente tu navegador
   - O visita manualmente: `http://localhost:8000`

### Opción 2: Servidor Web Estático

Si tienes un servidor web (Apache, Nginx, etc.), simplemente:

1. Sube todos los archivos al directorio web
2. Accede a `index.html` desde tu navegador

### Opción 3: GitHub Pages

Para usar con GitHub Pages:

1. Sube los archivos a un repositorio de GitHub
2. Activa GitHub Pages en la configuración del repositorio
3. Selecciona la rama `main` como fuente
4. La página estará disponible en: `https://tu-usuario.github.io/nombre-repositorio`

## 🎨 Personalización

### Colores y Estilos

Puedes modificar los colores principales editando las variables CSS en `styles.css`:

```css
/* Colores principales */
--primary-color: #3498db;    /* Azul principal */
--secondary-color: #2c3e50;  /* Azul oscuro */
--accent-color: #e74c3c;     /* Rojo de acento */
--success-color: #22c55e;    /* Verde */
```

### Contenido

Para actualizar el contenido:

1. **Información general**: Edita las secciones en `index.html`
2. **Fecha de actualización**: Cambia la fecha en el header
3. **Información de contacto**: Actualiza la sección de contacto

## 📱 Responsive Design

La página está optimizada para:

- **Móviles**: 320px - 768px
- **Tablets**: 768px - 1024px  
- **Escritorio**: 1024px+

## 🔧 Configuración del Servidor

### Argumentos del Servidor Python

```bash
python server.py --help
```

Opciones disponibles:
- `--port, -p`: Puerto del servidor (por defecto: 8000)
- `--no-browser`: No abrir navegador automáticamente

### Headers de Seguridad

El servidor incluye headers de seguridad:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Cache-Control: no-cache`

## 🌐 Despliegue

### GitHub Pages

1. Crea un repositorio en GitHub
2. Sube los archivos `index.html` y `styles.css`
3. Ve a Settings > Pages
4. Selecciona "Deploy from a branch"
5. Elige la rama `main`
6. Tu página estará en: `https://tu-usuario.github.io/nombre-repositorio`

### Netlify

1. Conecta tu repositorio de GitHub a Netlify
2. Configura el build command (opcional)
3. Establece `index.html` como página de inicio
4. Despliega automáticamente

### Vercel

1. Instala Vercel CLI: `npm i -g vercel`
2. Ejecuta `vercel` en el directorio del proyecto
3. Sigue las instrucciones para desplegar

## 📄 Contenido de la Política

La política de privacidad incluye las siguientes secciones:

- ✅ Información General
- ✅ Datos del Desarrollador
- ✅ Información Recopilada
- ✅ Uso de la Información
- ✅ Almacenamiento de Datos
- ✅ Permisos de la Aplicación
- ✅ Compartir Información
- ✅ Seguridad de Datos
- ✅ Derechos del Usuario
- ✅ Privacidad de Menores
- ✅ Cambios en el Dispositivo
- ✅ Actualizaciones de la Política
- ✅ Cumplimiento Legal
- ✅ Información de Contacto

## 🔒 Seguridad

- No se recopilan datos personales
- Todos los datos se almacenan localmente
- Sin conexión a internet requerida
- Cumple con políticas de Google Play

## 📞 Soporte

Para soporte técnico o preguntas sobre la política:

- **Email**: ivohrn.1@gmail.com
- **Desarrollador**: IvohRN
- **Aplicación**: Asistente YaYa

## 📝 Licencia

Este proyecto está disponible para uso personal y comercial. El contenido de la política de privacidad es específico para la aplicación "Asistente YaYa".

## 🔄 Actualizaciones

Para actualizar la política:

1. Modifica el contenido en `index.html`
2. Actualiza la fecha de "última actualización"
3. Incrementa el número de versión si es necesario
4. Redespliega la página

---

**Desarrollado por**: IvohRN  
**Fecha**: 30 de septiembre de 2025  
**Versión**: 1.0
