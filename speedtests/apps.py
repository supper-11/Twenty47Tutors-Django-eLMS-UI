from django.apps import AppConfig
class SpeedtestsConfig(AppConfig):
    name='speedtests'
    def ready(self):
        from . import signals  # noqa
