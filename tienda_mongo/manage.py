#!/usr/bin/env python
import os
import sys

# =====================================================================
# 🚀 SÚPER PARCHE ULTRA-COMPATIBILIDAD V3: DJONGO + PYMONGO 4+ + DJANGO 4.1+
# =====================================================================
try:
    # 1. Parche básico para colecciones y bases de datos sincrónicas
    from pymongo.synchronous.collection import Collection
    from pymongo.synchronous.database import Database
except ImportError:
    from pymongo.collection import Collection
    from pymongo.database import Database

def patched_update(self, spec, document, *args, **kwargs):
    kwargs.pop('multi', None)  # Djongo envía 'multi=True', PyMongo 4 lo rechaza
    return self.update_many(spec, document, *args, **kwargs)

Collection.update = patched_update
Database.__bool__ = lambda self: True

# Corregir la eliminación de .count() en PyMongo 4+
Collection.count = lambda self, filter=None, **kwargs: self.count_documents(filter or {}, **kwargs)


# 2. IGNORAR EL CIERRE PERMANENTE DEL CLIENTE (Evita: Cannot use MongoClient after close)
try:
    from pymongo.synchronous.mongo_client import MongoClient
except ImportError:
    from pymongo import MongoClient

MongoClient.close = lambda self: None  # Hace que el cierre sea seguro y reutilizable en dev


# 3. Parche para el compilador de Django 4+ y cláusulas SQL complejas
try:
    from djongo.base import DatabaseWrapper
    from djongo.operations import DatabaseOperations
    from django.db.backends.base.features import BaseDatabaseFeatures

    class PatchedDatabaseOperations(DatabaseOperations):
        def conditional_expression_supported_in_where_clause(self, expression):
            return False

    DatabaseWrapper.ops_class = PatchedDatabaseOperations

    # Desactivar cláusulas RETURNING que MongoDB no entiende
    BaseDatabaseFeatures.insert_with_returning = False
    BaseDatabaseFeatures.can_return_rows_from_bulk_insert = False
except Exception:
    pass
# =====================================================================

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_mongo.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se pudo importar Django. Verifica que esté instalado y que "
            "el entorno virtual esté activado."
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()