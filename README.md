# Tarea Semana 18 - Login en Django

Sistema hecho en Django con login de usuarios. La página principal se puede ver sin iniciar sesión, pero las secciones **Perfil** y **Panel** redirigen al login si no hay sesión iniciada.

## Qué incluye

- Registro de usuarios
- Inicio y cierre de sesión
- Página principal pública
- Secciones protegidas (Perfil y Panel)
- CSS básico

## Cómo correrlo

```
git clone https://github.com/Suminnnx/tarea-login-django-semana18.git
cd tarea-login-django-semana18
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
```

Luego abrir http://127.0.0.1:8000/

El comando `migrate` es necesario porque la base de datos no se sube al repositorio. Para probar el login hay que crear un usuario desde la opción **Registro**.
