from django.apps import AppConfig

class SobretiemposConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sobretiempos'  # ✅ debe ser el nombre del paquete, todo en minúsculas
