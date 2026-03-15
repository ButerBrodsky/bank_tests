import httpx
from http import HTTPStatus


class ResponseSpecs:
    @staticmethod
    def request_ok():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.OK, response.text

        return confirm

    @staticmethod
    def request_created():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.CREATED, response.text

        return confirm

    @staticmethod
    def request_bad():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.BAD_REQUEST, response.text

        return confirm

    @staticmethod
    def request_not_found():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        return confirm

    @staticmethod
    def request_forbidden():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.FORBIDDEN, response.text

        return confirm

    @staticmethod
    def request_unauthorized():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.UNAUTHORIZED, response.text

        return confirm

    @staticmethod
    def request_unprocessable_content():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.UNPROCESSABLE_CONTENT, response.text

        return confirm

    @staticmethod
    def request_conflict():
        def confirm(response: httpx.Response):
            assert response.status_code == HTTPStatus.CONFLICT, response.text

        return confirm