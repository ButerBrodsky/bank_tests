from typing import Callable, Dict, Optional, Union

from src.main.api.configs.config import Config
from src.main.api.foundation.endpoint import Endpoint


class BaseApiClient:
    def __init__(self, request_spec: Dict[str, str], endpoint: Endpoint, response_spec: Callable):
        self.request_spec = request_spec
        self.endpoint = endpoint
        self.response_spec = response_spec

        self.base_url = Config().backend_url
        if not self.base_url:
            raise ValueError("backendUrl is not set in config")

    def build_url(self, path_id: Optional[Union[str, int]] = None) -> str:
        url = f"{self.base_url}{self.endpoint.value.url}"
        if path_id is not None:
            url = f"{url}/{path_id}"
        return url