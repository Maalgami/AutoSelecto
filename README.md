# AutoSelecto
Aplicativo web para una concesionaria de autos

## Autores
- Marcelo Alejandro García Millán
- Janiert Sebastián Salas Castillo
- Diego Fernando Victoria López


## Como ejecutar el código con ambiente virtual:

1. Instala el paquete "virtualenv":

```
pip install virtualenv 
```

2. Para crear el ambiente virtual llamado ".venv":

```
python -m venv .venv
```

3. Para ejecutar el ambiente virtual:

- Windows:

```
.\venv\Scripts\activate
```
- Mac:

```
source .venv/bin/activate
```

4. Realizar las instalaciones de las dependencias (procure haber ejecutado el ambiente virtual):

```
pip install -r requirements.txt
```

5. Para realizar las migraciones a la base de datos de postgres (NOTA: Asegurarse de las respectivas credenciales de acceso a su BD local):

- Windows:

```
python manage.py makemigrations
python manage.py migrate
```

- Mac:

```
python3 manage.py makemigrations
python3 manage.py migrate
```

6. Para ejecutar el servidor Django:

```
python manage.py runserver
```

7. Para cerrar el ambiente virtual:

```
deactivate
```
