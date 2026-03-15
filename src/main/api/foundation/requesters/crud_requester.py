from typing import Optional

import requests
import allure

from requests import Response

from src.main.api.foundation.http_requester import HTTPRequester
from src.main.api.models.base_model import BaseModel


class CrudRequester(HTTPRequester):
    def post(self, model: Optional[BaseModel]) -> Response:
        body = model.model_dump(by_alias=True) if model is not None else ""
        url = self.build_url()

        with allure.step(f"POST {url}"):
            allure.attach(str(body), "Request body", allure.attachment_type.JSON)

        response = requests.post(
            url=url,
            headers=self.request_spec,
            json=body,
        )

        allure.attach(str(response.text), "Response body", allure.attachment_type.JSON)
        self.response_spec(response)
        return response

    def delete(self, user_id: int) -> Response:
        url = self.build_url(user_id)

        response = requests.delete(
            url=url,
            headers=self.request_spec,
        )

        self.response_spec(response)
        return response

    def get(self, path_id: int) -> Response:
        url = self.build_url(path_id)

        response = requests.get(
            url=url,
            headers=self.request_spec,
        )

        with allure.step(f"GET request to {url}"):
            allure.attach(str(response.request.headers), "Request headers", allure.attachment_type.JSON)
            allure.attach(str(response.text), "Response body", allure.attachment_type.JSON)

        self.response_spec(response)
        return response
