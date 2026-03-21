from src.main.api.models.response_dto.transaction_history_response import TransactionHistoryResponse
from src.main.api.foundation.requesters.crud_requester import CrudClient
from src.main.api.models.request_dto.credit_application_request import CreditApplicationRequest
from src.main.api.models.request_dto.credit_repay_request import CreditRepayRequest
from src.main.api.models.request_dto.deposit_request import DepositRequest
from src.main.api.models.request_dto.transfer_deposit_request import TransferDepositRequest
from src.main.api.models.response_dto.transfer_deposit_response import TransferDepositResponse
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidatedCrudClient
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            endpoint=Endpoint.CREATE_ACCOUNT,
            response_spec=ResponseSpecs.request_created()
        ).post()

        return response

    def create_account_conflict(self, user_request: CreateUserRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREATE_ACCOUNT,
            response_spec=ResponseSpecs.request_conflict()
        ).post(None)

    def replenish_deposit(self, create_user_request: CreateUserRequest,
                          replenish_deposit_request: DepositRequest):
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            endpoint=Endpoint.REPLENISH_DEPOSIT,
            response_spec=ResponseSpecs.request_ok()
        ).post(replenish_deposit_request)

        return response

    def replenish_deposit_bad_request(self, user_request: CreateUserRequest, replenish_deposit_request: DepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.REPLENISH_DEPOSIT,
            response_spec=ResponseSpecs.request_bad()
        ).post(replenish_deposit_request)

    def replenish_deposit_not_found(self, user_request: CreateUserRequest, replenish_deposit_request: DepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.REPLENISH_DEPOSIT,
            response_spec=ResponseSpecs.request_not_found()
        ).post(replenish_deposit_request)

    def replenish_deposit_unauthorized(self, replenish_deposit_request: DepositRequest):
        CrudClient(
            request_spec=RequestSpecs.unauth_headers(),
            endpoint=Endpoint.REPLENISH_DEPOSIT,
            response_spec=ResponseSpecs.request_unauthorized()
        ).post(replenish_deposit_request)

    def replenish_deposit_forbidden_as_admin(self, replenish_deposit_request: DepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers("admin", "123456"),
            endpoint=Endpoint.REPLENISH_DEPOSIT,
            response_spec=ResponseSpecs.request_forbidden()
        ).post(replenish_deposit_request)

    def transfer_deposit(self, user_request: CreateUserRequest,
                         transfer_deposit_request: TransferDepositRequest) -> TransferDepositResponse:
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_ok()
        ).post(transfer_deposit_request)

        return response

    def transfer_deposit_bad_request(self, user_request: CreateUserRequest,
                                     transfer_deposit_request: TransferDepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_bad()
        ).post(transfer_deposit_request)

    def transfer_deposit_unprocessable(self, user_request: CreateUserRequest,
                                       transfer_deposit_request: TransferDepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_unprocessable_content()
        ).post(transfer_deposit_request)

    def transfer_deposit_not_found(self, user_request: CreateUserRequest,
                                   transfer_deposit_request: TransferDepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_not_found()
        ).post(transfer_deposit_request)

    def transfer_deposit_unauthorized(self, transfer_deposit_request: TransferDepositRequest):
        CrudClient(
            request_spec=RequestSpecs.unauth_headers(),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_unauthorized()
        ).post(transfer_deposit_request)

    def transfer_deposit_forbidden_as_admin(self, transfer_deposit_request: TransferDepositRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers("admin", "123456"),
            endpoint=Endpoint.TRANSFER_DEPOSIT,
            response_spec=ResponseSpecs.request_forbidden()
        ).post(transfer_deposit_request)

    def credit_application(self, user_request: CreateUserRequest, credit_request: CreditApplicationRequest):
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREDIT_APPLICATION,
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request)

        return response

    def credit_application_bad_request(self, user_request: CreateUserRequest, credit_request: CreditApplicationRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREDIT_APPLICATION,
            response_spec=ResponseSpecs.request_bad()
        ).post(credit_request)

    def credit_application_not_found(self, user_request: CreateUserRequest, credit_request: CreditApplicationRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREDIT_APPLICATION,
            response_spec=ResponseSpecs.request_not_found()
        ).post(credit_request)

    def credit_repay(self, user_request: CreateUserRequest, credit_repay: CreditRepayRequest):
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREDIT_REPAY,
            response_spec=ResponseSpecs.request_ok()
        ).post(credit_repay)

        return response

    def credit_repay_unprocessable(self, user_request: CreateUserRequest, credit_repay: CreditRepayRequest):
        CrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.CREDIT_REPAY,
            response_spec=ResponseSpecs.request_unprocessable_content()
        ).post(credit_repay)

    def transaction_history(self, user_request: CreateUserRequest, account_id) -> TransactionHistoryResponse:
        response = ValidatedCrudClient(
            request_spec=RequestSpecs.auth_headers(user_request.username, user_request.password),
            endpoint=Endpoint.TRANSACTION_HISTORY,
            response_spec=ResponseSpecs.request_ok()
        ).get(account_id)

        return response