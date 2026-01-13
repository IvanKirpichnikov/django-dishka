from django.apps import AppConfig

from example_dishka.dishka import setup_dishka


class ExampleDishkaConfig(AppConfig):
    name = 'example_dishka'

    _state = "not_ready"

    def ready(self) -> None:
        if self.__class__._state == "ready":
            return

        setup_dishka()

        self.__class__._state = "ready"

        return super().ready()
