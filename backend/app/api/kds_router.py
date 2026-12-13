from collections.abc import Callable, Coroutine
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute

from app.dependencies import get_kds_service
from app.schemas.kds_schemas import KDSErrorDTO, KDSTaskDTO, TaskStatusUpdate
from app.services.kds_service import (
    KDSService,
    TaskConflictError,
    TaskDataError,
    TaskNotFoundError,
)


class KDSRoute(APIRoute):
    # Keep Polish error messages local to the kitchen endpoints.
    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        handler = super().get_route_handler()

        async def handle(request: Request) -> Response:
            try:
                return await handler(request)
            except TaskNotFoundError as exc:
                raise HTTPException(404, detail=str(exc)) from exc
            except TaskConflictError as exc:
                raise HTTPException(409, detail=str(exc)) from exc
            except RequestValidationError as exc:
                raise HTTPException(422, detail="Sprawdź ID zadania i pole „status”.") from exc
            except TaskDataError as exc:
                raise HTTPException(500, detail=str(exc)) from exc

        return handle


router = APIRouter(
    prefix="/tasks",
    tags=["Kuchnia / KDS"],
    route_class=KDSRoute,
    responses={500: {"model": KDSErrorDTO}},
)
Service = Annotated[KDSService, Depends(get_kds_service)]


@router.get("", response_model=list[KDSTaskDTO])
def get_queue(service: Service) -> list[KDSTaskDTO]:
    return service.get_queue()


@router.patch(
    "/{id}/status",
    response_model=KDSTaskDTO,
    responses={code: {"model": KDSErrorDTO} for code in (404, 409, 422)},
)
def update_task_status(
    task_id: Annotated[int, Path(alias="id")],
    body: TaskStatusUpdate,
    service: Service,
) -> KDSTaskDTO:
    return service.update_task_status(task_id, body.status)
