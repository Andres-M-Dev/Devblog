## Instalación

```bash
git clone <URL_DEL_REPO>
cd blogproject

python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abrir: **http://127.0.0.1:8000**

---

## Orden para probar las funcionalidades

### 1. Registro
- Ir a `/accounts/registro/` o hacer clic en **Signup** en la nav
- Ingresar username, email y contraseña

### 2. Login
- Si ya tienes cuenta, ir a `/accounts/login/` o clic en **Login**

### 3. Home
- Ruta `/` — muestra posts recientes. Si no hay posts dice "No hay páginas aún"

### 4. About
- Ruta `/about/` — página de presentación del autor

### 5. Crear categoría (requiere login)
- Click en **Categorías** en la nav → clic en **+ Nueva Categoría**
- Las categorías se usan al crear posts

### 6. Crear post (requiere login)
- Click en **+ Nuevo Post** en la nav (solo visible logueado)
- Completar: título, resumen, contenido (editor CKEditor), imagen y categoría

### 7. Ver posts / Pages
- Click en **Pages** en la nav → ruta `/pages/`
- Click en **Leer más** para ver el detalle → ruta `/pages/<id>/`
- Si no hay posts muestra "No hay páginas aún"

### 8. Editar / Eliminar post (requiere login)
- Desde el listado o el detalle, usar los botones Editar / Eliminar

### 9. Buscar posts
- Click en **Buscar** en la nav → ruta `/buscar/`
- Si no encuentra nada muestra mensaje de sin resultados

### 10. Perfil
- Click en tu nombre de usuario en la nav → ruta `/accounts/perfil/`
- Ver nombre, apellido, email, avatar y biografía
- Botón **Editar perfil**: cambiar nombre, apellido, email, foto y bio
- Botón **Cambiar contraseña**

### 11. Messages (mensajería)
- Click en **Messages** en la nav → ruta `/mensajes/`
- Click en **+ Nuevo mensaje** → seleccionar destinatario, escribir asunto y mensaje
- Los mensajes no leídos aparecen en negrita con etiqueta "nuevo"

### 12. Admin
- Ruta `/admin/` con el superusuario
- Desde ahí se pueden gestionar todos los modelos

---

## Estructura

```
blogproject/
├── blogproject/         # Configuración
│   ├── settings.py
│   └── urls.py
├── blog/                # Posts y Categorías
│   ├── models.py        # Post, Categoria
│   ├── views.py         # CBV + funciones con @login_required
│   ├── forms.py
│   ├── urls.py          # rutas /pages/ y /about/
│   └── templates/blog/
│       ├── base.html
│       ├── inicio.html
│       ├── about.html
│       ├── lista_posts.html
│       ├── detalle_post.html
│       ├── formulario_post.html
│       ├── lista_categorias.html
│       ├── formulario_categoria.html
│       └── buscar.html
├── accounts/            # Usuarios
│   ├── models.py        # Perfil
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/accounts/
│       ├── registro.html
│       ├── login.html
│       ├── perfil.html
│       ├── editar_perfil.html
│       └── cambiar_password.html
├── mensajes/            # Mensajería
│   ├── models.py        # Mensaje
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/mensajes/
│       ├── bandeja.html
│       ├── ver_mensaje.html
│       └── formulario_mensaje.html
├── requirements.txt
├── .gitignore
└── manage.py

