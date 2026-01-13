from typing import ClassVar, NewType
from dishka import Container, Provider, Scope, make_container
from dishka.integrations.base import wrap_injection


def inject(f):
    return wrap_injection(
        func=f,
        container_getter=lambda args, kwargs: args[0].dishka_container__,
    )

class DishkaContainerHolder:
    container: ClassVar[Container]

AppDep = NewType("AppDep", str)
RequestDep = NewType("RequestDep", str)

def setup_dishka():
    p = Provider(scope=Scope.APP)
    p.provide(lambda: AppDep("APP DEP"), provides=AppDep)
    p.provide(lambda: AppDep("REQUEST DEP"), provides=RequestDep)

    container = make_container(p)
    DishkaContainerHolder.container = container

class DishkaMiddleware:
    def __init__(self, get_response):
        self._get_response = get_response

    def __call__(self, request):
        with DishkaContainerHolder.container() as container:
            request.dishka_container__ = container
            return self._get_response(request)
