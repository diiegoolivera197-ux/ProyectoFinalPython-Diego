# 🍷 Blog Personal - Proyecto Final Coderhouse

Este proyecto es una plataforma de blog completa desarrollada con **Python y Django**. Permite a los usuarios registrarse, gestionar su perfil con avatar y publicar artículos utilizando un editor de texto enriquecido. El diseño ha sido personalizado con una estética profesional en tonos **Bordó y Blanco**.

## ✨ Funcionalidades
- **Sistema de Cuentas:** Registro de usuarios, inicio de sesión (Login) y cierre de sesión (Logout).
- **Perfil de Usuario:** Vista de perfil con visualización de Avatar y Biografía.
- **Edición de Perfil:** Formulario para actualizar datos personales, subir fotos de perfil y editar la biografía.
- **Blog (CRUD):** - Creación de artículos con título, subtítulo, imagen y contenido.
  - Listado de todos los artículos publicados.
  - Vista detallada de cada post.
  - Edición y borrado de artículos (protegido para el autor).
- **Buscador:** Filtrado de artículos por título con validación de resultados no encontrados.
- **Seguridad:** Uso de `LoginRequiredMixin` para proteger rutas sensibles.

## 🛠️ Tecnologías y Librerías
- **Django 6.0.3:** Framework principal.
- **Bootstrap 5:** Para el diseño responsivo y estilos CSS.
- **Django CKEditor:** Para permitir formato de texto (negritas, listas, etc.) en los artículos.
- **Pillow:** Para el procesamiento y carga de imágenes (Avatares y Postales).
- **SQLite3:** Base de datos por defecto.

## 🚀 Instalación y Ejecución

1. **Clonar el proyecto e ingresar a la carpeta:**
   ```bash
   git clone <url-del-repositorio>
   cd "TP FINAL"
📁 Estructura del Proyecto
accounts/: Gestión de usuarios, perfiles y autenticación.
pages/: Gestión de la lógica del blog (vistas, modelos de post, urls).
templates/: Plantillas HTML organizadas por aplicación y herencia de base.html.
media/: Almacenamiento de imágenes subidas por los usuarios.

## 🎥 Video de Presentación
Puedes ver la demostración del funcionamiento de la plataforma en el siguiente enlace:
[https://drive.google.com/drive/folders/1gchb8NAIF9tPT9-ZkNxJiBKxmTTC2sqX?usp=sharing]