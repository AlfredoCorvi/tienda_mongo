# 🍃 TiendaMongo — Django + MongoDB

CRUD de productos construido con **Django 4.2** y **MongoDB 7** como base de datos.  
Proyecto de práctica para la clase de Bases de Datos No Relacionales.

---

## 📋 Requisitos previos

| Herramienta | Versión mínima | Descarga |
|---|---|---|
| Python | 3.10 o superior | https://www.python.org/downloads/ |
| MongoDB Community | 7.0 | https://www.mongodb.com/try/download/community |
| Git | Cualquiera | https://git-scm.com/download/win |
| mongosh (shell) | Incluido con MongoDB | — |

---

## 🗄️ PARTE 1 — Configurar MongoDB

> Hacer esto **antes** de clonar el proyecto.  
> Abrir **PowerShell como Administrador**.

### 1.1 Verificar que MongoDB está corriendo

```powershell
Get-Service -Name MongoDB
```

Si dice `Stopped`, iniciarlo:

```powershell
net start MongoDB
```

### 1.2 Activar autenticación (si no lo hiciste en clase)

Abrir el archivo de configuración:

```powershell
notepad "C:\Program Files\MongoDB\Server\7.0\bin\mongod.cfg"
```

Buscar o agregar la sección `security` al final del archivo:

```yaml
security:
  authorization: enabled
```

Guardar y reiniciar el servicio:

```powershell
net stop MongoDB
net start MongoDB
```

### 1.3 Crear el usuario administrador

```powershell
mongosh
```

Dentro del shell de MongoDB:

```javascript
use admin

db.createUser({
  user: "adminDB",
  pwd:  "Admin2026!",
  roles: [
    { role: "userAdminAnyDatabase", db: "admin" },
    { role: "readWriteAnyDatabase", db: "admin" },
    { role: "dbAdminAnyDatabase",   db: "admin" }
  ]
})

exit
```

### 1.4 Crear el usuario de la aplicación

```powershell
mongosh -u adminDB -p Admin2026! --authenticationDatabase admin
```

```javascript
use tienda_db

db.createUser({
  user: "app_tienda",
  pwd:  "App2026!",
  roles: [{ role: "readWrite", db: "tienda_db" }]
})

exit
```

### 1.5 Insertar datos de ejemplo (opcional)

```powershell
mongosh -u app_tienda -p App2026! --authenticationDatabase tienda_db
```

```javascript
use tienda_db

db.tienda_app_producto.insertMany([
  { sku:"ELEC-01", nombre:"Laptop Pro",        categoria:"electronica", precio:18999, stock:25, activo:true,  fecha_alta: new Date() },
  { sku:"ELEC-02", nombre:"Mouse Inalámbrico", categoria:"electronica", precio:450,   stock:150, activo:true, fecha_alta: new Date() },
  { sku:"ROPA-01", nombre:"Camiseta Polo",     categoria:"ropa",        precio:350,   stock:200, activo:true, fecha_alta: new Date() }
])

exit
```

> **Nota:** La colección se llama `tienda_app_producto` porque Django la nombra como `<app>_<modelo>` en minúsculas.

---

## 🐍 PARTE 2 — Clonar y configurar el proyecto Django

### 2.1 Clonar el repositorio

Abrir PowerShell en la carpeta donde quieras guardar el proyecto:

```powershell
cd C:\Users\TuUsuario\Documents

git clone https://github.com/TU_USUARIO/tienda_mongo.git

cd tienda_mongo
```

### 2.2 Crear el entorno virtual

```powershell
python -m venv venv
```

Activarlo:

```powershell
venv\Scripts\activate
```

> Sabes que está activo cuando ves `(venv)` al inicio de la línea en PowerShell.

### 2.3 Instalar las dependencias

```powershell
pip install -r requirements.txt
```

Esto instalará:
- `Django 4.2` — el framework web
- `djongo` — el conector que une Django con MongoDB
- `pymongo` — el driver de MongoDB para Python

### 2.4 Verificar la configuración de base de datos

Abrir el archivo `tienda_mongo/settings.py` y revisar que los datos coincidan con los que configuraste en MongoDB:

```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'tienda_db',
        'CLIENT': {
            'host': 'localhost',
            'port': 27017,
            'username': 'app_tienda',   # ← el usuario que creaste
            'password': 'App2026!',     # ← su contraseña
            'authSource': 'tienda_db',
        }
    }
}
```

Si usaste un usuario o contraseña diferente, cámbialo aquí.

### 2.5 Aplicar las migraciones

```powershell
python manage.py migrate
```

> Djongo crea automáticamente las colecciones necesarias en MongoDB. No necesitas crear tablas manualmente.

### 2.6 Iniciar el servidor

```powershell
python manage.py runserver
```

Abrir el navegador en:

```
http://127.0.0.1:8000
```

¡Listo! Deberías ver la lista de productos de TiendaMongo. 🎉

---

## 🖥️ Pantallas del CRUD

| URL | Descripción |
|---|---|
| `/` | Lista de productos con búsqueda y estadísticas |
| `/producto/nuevo/` | Formulario para crear producto |
| `/producto/<id>/` | Detalle del producto (con vista del documento MongoDB) |
| `/producto/<id>/editar/` | Formulario para editar |
| `/producto/<id>/eliminar/` | Confirmar y eliminar |

---

## 🔍 Verificar en MongoDB que el CRUD funciona

Abrir una segunda terminal y conectarse a MongoDB mientras usas la app:

```powershell
mongosh -u app_tienda -p App2026! --authenticationDatabase tienda_db
```

```javascript
use tienda_db

// Ver todos los productos que Django ha guardado
db.tienda_app_producto.find().pretty()

// Contar cuántos hay
db.tienda_app_producto.countDocuments()

// Buscar uno por nombre
db.tienda_app_producto.find({ nombre: "Laptop Pro" })

// Ver el último insertado
db.tienda_app_producto.find().sort({ _id: -1 }).limit(1).pretty()
```

---

## ⚡ Comandos rápidos de referencia

```powershell
# Activar el entorno virtual
venv\Scripts\activate

# Iniciar el servidor de desarrollo
python manage.py runserver

# Detener el servidor
Ctrl + C

# Desactivar el entorno virtual
deactivate

# Ver los logs de Django con más detalle
python manage.py runserver --verbosity 2
```

---

## 🗂️ Estructura del proyecto

```
tienda_mongo/
│
├── tienda_mongo/           # Configuración principal de Django
│   ├── settings.py         # ← Aquí está la conexión a MongoDB
│   ├── urls.py             # URLs del proyecto
│   └── wsgi.py
│
├── tienda_app/             # La aplicación del CRUD
│   ├── models.py           # Modelo Producto (colección en MongoDB)
│   ├── views.py            # Lógica: listar, crear, editar, eliminar
│   ├── forms.py            # Formulario con validaciones
│   ├── urls.py             # Rutas de la app
│   └── templates/
│       └── tienda_app/
│           ├── base.html               # Plantilla base (navbar, estilos)
│           ├── lista.html              # Vista principal
│           ├── form.html               # Formulario crear/editar
│           ├── detalle.html            # Detalle con vista del documento
│           └── confirmar_eliminar.html # Confirmación de borrado
│
├── requirements.txt        # Dependencias de Python
├── manage.py               # Comando principal de Django
└── README.md               # Este archivo
```

---

## ❓ Solución de problemas frecuentes

### Error: "Authentication failed"
```
MongoClient: Authentication failed
```
**Solución:** Verificar usuario y contraseña en `settings.py`. Asegurarse de que el servicio MongoDB está corriendo:
```powershell
Get-Service MongoDB
net start MongoDB
```

---

### Error: "No module named 'djongo'"
```
ModuleNotFoundError: No module named 'djongo'
```
**Solución:** El entorno virtual no está activado o no se instalaron las dependencias:
```powershell
venv\Scripts\activate
pip install -r requirements.txt
```

---

### Error al migrar con djongo y Python 3.12+
Si `python manage.py migrate` falla con errores de `sqlparse`, usar Python 3.10 o 3.11, que son más compatibles con djongo.

---

### Puerto 8000 ocupado
```powershell
# Usar otro puerto
python manage.py runserver 8080
# Luego abrir: http://127.0.0.1:8080
```

---

## 📚 Tecnologías utilizadas

- **Django 4.2** — Framework web de Python
- **djongo** — ORM que conecta Django con MongoDB
- **pymongo** — Driver oficial de MongoDB para Python
- **MongoDB 7** — Base de datos NoSQL
- **Bootstrap 5** — Estilos y componentes visuales
- **Bootstrap Icons** — Íconos
