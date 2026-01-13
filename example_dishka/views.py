from dishka import FromDishka
from django.http import HttpResponse

from example_dishka.dishka import AppDep, RequestDep, inject


@inject
def index(
    request,
    app_dep: FromDishka[AppDep],
    request_dep: FromDishka[RequestDep],
):
    return HttpResponse(f"{app_dep} - {request_dep}")

