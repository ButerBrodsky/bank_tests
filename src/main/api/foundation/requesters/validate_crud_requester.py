import allure
from typing import Callable, Dict, Optional

from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.http_requester import HTTPRequester
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.models.base_model import BaseModel


class ValidateCrudRequester(HTTPRequester):
    def __init__(self, request_spec: Dict[str, str], endpoint: Endpoint, response_spec: Callable):
        super().__init__(request_spec, endpoint, response_spec)
        self.crud_requester = CrudRequester(
            request_spec=request_spec,
            endpoint=endpoint,
            response_spec=response_spec)

    def post(self, model: Optional[BaseModel] = None) -> BaseModel:
        response = self.crud_requester.post(model)

        with allure.step(f"POST {self.build_url()} and Validated Model"):
            allure.attach(f"Validated Model response: {self.endpoint.value.response_model.__name__}")

        return self.endpoint.value.response_model.model_validate(response.json())

    def delete(self, user_id: int) -> BaseModel:
        response = self.crud_requester.delete(user_id)
        return self.endpoint.value.response_model.model_validate(response.json())

    def get(self, path_id: int) -> BaseModel:
        response = self.crud_requester.get(path_id)

        with allure.step(f"GET {self.build_url(path_id)} and Validated Model"):
            allure.attach(f"Validated Model response: {self.endpoint.value.response_model.__name__}")

        return self.endpoint.value.response_model.model_validate(response.json())