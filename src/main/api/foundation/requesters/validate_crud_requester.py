from typing import Callable, Dict, Optional

from src.main.api.foundation.allure_utils import allure_attach
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.http_requester import BaseApiClient
from src.main.api.foundation.requesters.crud_requester import CrudClient
from src.main.api.models.base_model import BaseModel


class ValidatedCrudClient(BaseApiClient):
    def __init__(self, request_spec: Dict[str, str], endpoint: Endpoint, response_spec: Callable):
        super().__init__(request_spec, endpoint, response_spec)
        self.crud_client = CrudClient(
            request_spec=request_spec,
            endpoint=endpoint,
            response_spec=response_spec)

    @allure_attach
    def post(self, model: Optional[BaseModel] = None) -> BaseModel:
        response = self.crud_client.post(model)
        return self.endpoint.value.response_model.model_validate(response.json())

    @allure_attach
    def delete(self, user_id: int) -> BaseModel:
        response = self.crud_client.delete(user_id)
        return self.endpoint.value.response_model.model_validate(response.json())

    @allure_attach
    def get(self, path_id: int) -> BaseModel:
        response = self.crud_client.get(path_id)
        return self.endpoint.value.response_model.model_validate(response.json())
