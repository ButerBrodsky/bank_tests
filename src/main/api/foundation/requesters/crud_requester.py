from typing import Optional

import requests

from requests import Response

from src.main.api.foundation.allure_utils import allure_attach
from src.main.api.foundation.http_requester import BaseApiClient
from src.main.api.models.base_model import BaseModel


class CrudClient(BaseApiClient):
    @allure_attach
    def post(self, model: Optional[BaseModel]) -> Response:
        body = model.model_dump(by_alias=True) if model is not None else ""
        url = self.build_url()

        response = requests.post(
            url=url,
            headers=self.request_spec,
            json=body,
        )

        self.response_spec(response)
        return response

    @allure_attach
    def delete(self, user_id: int) -> Response:
        url = self.build_url(user_id)

        response = requests.delete(
            url=url,
            headers=self.request_spec,
        )

        self.response_spec(response)
        return response

    @allure_attach
    def get(self, path_id: int) -> Response:
        url = self.build_url(path_id)

        response = requests.get(
            url=url,
            headers=self.request_spec,
        )

        self.response_spec(response)
        return response
