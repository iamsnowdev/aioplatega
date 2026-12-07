import aiohttp
import uuid

from typing import Any

from .models import (
    CreateSubscriptionRequest,
    CreateSubscriptionResponse,
    GetSubscriptionResponse,
    GetSubscriptionsResponse,
    GetSubscriptionsQueries,
    CancelSubscriptionResponse,
    SubscriptionUpdateSupportedResponse,
    UpdateSubscriptionRequest,
    UpdateSubscriptionResponse,
    SubscriptionTrialSupportedResponse,
    CreatePaymentLinkRequest,
    CreatePaymentLinkResponse,
    GetPaymentLinkResponse,
    GetPaymentLinkTransactionsResponse,
    GetPaymentLinkTransactionsQueries,
    DeactivatePaymentLinkRequest,
    DeactivatePaymentLinkResponse,
    CreatePaymentWithMethodRequest,
    CreatePaymentWithMethodResponse,
    CreatePaymentWithoutMethodRequest,
    CreatePaymentWithoutMethodResponse,
    GetQRResponse,
    GetPaymentResponse,
    ExportTransactionsCSVRequest,
    ExportTransactionsCSVResponse,
    ExportTransactionsExcelRequest,
    ExportTransactionsExcelResponse,
    ExportTransactionsJSONRequest,
    ExportTransactionsJSONResponse,
    ExportTransactionsJSONResponseData,
    GetBalancesResponse,
    GetBalancesResponseData,
    CancelSupportedResponse,
    CancelTransactionResponse,
    CancelTransactionPartiallyResponse,
    WithdrawCardHeaders,
    WithdrawCardRequest,
    WithdrawCardResponse,
    GetCardsHeaders,
    GetCardsResponse,
    GetCardsResponseData,
    WithdrawCryptoWalletHeaders,
    WithdrawCryptoWalletRequest,
    WithdrawCryptoWalletResponse,
    GetCryptoWalletsHeaders,
    GetCryptoWalletsResponse,
    WithdrawSBPHeaders,
    WithdrawSBPRequest,
    WithdrawSBPResponse,
    GetSBPRecipientsHeaders,
    GetSBPRecipientsResponse,
    GetSBPRecipientsResponseData,
    GetSBPBanksHeaders,
    GetSBPBanksResponse,
    GetSBPBanksResponseData,
    WithdrawSteamHeaders,
    WithdrawSteamRequest,
    WithdrawSteamResponse
)

from .exceptions import PlategaAPIError


class PlategaClient:
    def __init__(
        self,
        merchant_id: str,
        secret_key: str,
        base_url: str = "https://app.platega.io"
    ):
        self.merchant_id = merchant_id
        self.secret_key = secret_key
        self.base_url = base_url
        self._headers = {
            "X-MerchantId": self.merchant_id,
            "X-Secret": self.secret_key,
            "Content-Type": "application/json"
        }
        self._session: aiohttp.ClientSession | None = None


    def _get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                base_url=self.base_url,
                headers=self._headers
            )

        return self._session


    async def _handle_response(
        self,
        method: str,
        url: str,
        payload: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        replace_headers: bool = False
    ) -> dict[str, Any]:
        session = self._get_session()

        skip_headers = set(session.headers.keys()) if replace_headers else None

        async with session.request(
            method=method,
            url=url,
            json=payload,
            headers=headers,
            skip_auto_headers=skip_headers
        ) as response:
            if response.status >= 400:
                message = await response.text()

                raise PlategaAPIError(
                    status_code=response.status,
                    message=message
                )
            elif response.status == 204:
                return {}
            
            return await response.json()


    # Subscriptions
    # Create subscription
    async def create_subscription(
        self,
        request: CreateSubscriptionRequest
    ) -> CreateSubscriptionResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        data = await self._handle_response(
            method="POST",
            url="/transaction/process",
            payload=payload
        )

        return CreateSubscriptionResponse.model_validate(data)


    # Get subscription
    async def get_subscription(
        self,
        subscription_id: str
    ) -> GetSubscriptionResponse:
        data = await self._handle_response(
            method="GET",
            url=f"/subscription/{subscription_id}"
        )

        return GetSubscriptionResponse.model_validate(data)


    # Get subscriptions
    async def get_subscriptions(
        self,
        query_params: GetSubscriptionsQueries
    ) -> GetSubscriptionsResponse:
        queries = query_params.model_dump(
            by_alias=True,
            mode="json"
        )
        url = "/subscription"
        count = 0

        for query, value in queries.items():
            if query is not None:
                if count == 0:
                    url += f"?{query}={value}"
                else:
                    url += f"&{query}={value}"

        data = await self._handle_response(
            method="GET",
            url=url
        )

        return GetSubscriptionsResponse.model_validate(data)


    # Cancel subscription
    async def cancel_subscription(
        self,
        subscription_id: str
    ) -> CancelSubscriptionResponse:
        data = await self._handle_response(
            method="POST",
            url=f"/subscription/{subscription_id}/cancel"
        )

        return CancelSubscriptionResponse.model_validate(data)


    # Subscription update supported
    async def subscription_update_supported(
        self,
        subscription_id: str
    ) -> SubscriptionUpdateSupportedResponse:
        data = await self._handle_response(
            method="GET",
            url=f"/subscription/{subscription_id}/update-supported"
        )

        return SubscriptionUpdateSupportedResponse.model_validate(data)


    # Update subscription
    async def update_subscription(
        self,
        subscription_id: str,
        request: UpdateSubscriptionRequest
    ) -> UpdateSubscriptionResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        data = await self._handle_response(
            method="POST",
            url=f"/subscription/{subscription_id}/update",
            payload=payload
        )

        return UpdateSubscriptionResponse.model_validate(data)


    # Subscription trial supported
    async def subscription_trial_supported(self) -> SubscriptionTrialSupportedResponse:
        data = await self._handle_response(
            method="GET",
            url="/subscription/trial-supported"
        )

        return SubscriptionTrialSupportedResponse.model_validate(data)


    # Payment links
    # Create payment link
    async def create_payment_link(
        self,
        request: CreatePaymentLinkRequest,
        idempotency_key: str | uuid.UUID | None = None
    ) -> CreatePaymentLinkResponse:
        idempotency_key = str(idempotency_key or uuid.uuid4())
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        headers = {
            "Idempotency-Key": idempotency_key
        }
        data = await self._handle_response(
            method="POST",
            url="/v2/payment-links",
            payload=payload,
            headers=headers
        )

        return CreatePaymentLinkResponse.model_validate(data)


    # Get payment link
    async def get_payment_link(
        self,
        payment_link_id: str
    ) -> GetPaymentLinkResponse:
        data = await self._handle_response(
            method="GET",
            url=f"/v2/payment-links/{payment_link_id}"
        )

        return GetPaymentLinkResponse.model_validate(data)


    # Get payment link transactions
    async def get_payment_link_transactions(
        self,
        query_params: GetPaymentLinkTransactionsQueries,
        payment_link_id: str
    ) -> GetPaymentLinkTransactionsResponse:
        queries = query_params.model_dump(
            by_alias=True,
            mode="json"
        )
        url = f"/v2/payment-links/{payment_link_id}/transactions"
        count = 0

        for query, value in queries.items():
            if value is not None:
                if count == 0:
                    url += f"?{query}={value}"
                else:
                    url += f"&{query}={value}"

        data = await self._handle_response(
            method="GET",
            url=url
        )

        return GetPaymentLinkTransactionsResponse.model_validate(data)


    # Deactivate payment link
    async def deactivate_payment_link(
        self,
        payment_link_id: str,
        request: DeactivatePaymentLinkRequest
    ) -> DeactivatePaymentLinkResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="POST",
            url=f"/v2/payment-links/{payment_link_id}/deactivate",
            payload=payload
        )

        return DeactivatePaymentLinkResponse.model_validate(data)


    # Create payment
    # Create payment with payment method
    async def create_payment_with_method(
        self,
        request: CreatePaymentWithMethodRequest
    ) -> CreatePaymentWithMethodResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        data = await self._handle_response(
            method="POST",
            url="/transaction/process",
            payload=payload
        )

        return CreatePaymentWithMethodResponse.model_validate(data)


    # Create payment without method
    async def create_payment_without_method(
        self,
        request: CreatePaymentWithoutMethodRequest
    ) -> CreatePaymentWithoutMethodResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        data = await self._handle_response(
            method="POST",
            url="/v2/transaction/process",
            payload=payload
        )

        return CreatePaymentWithoutMethodResponse.model_validate(data)


    # H2H
    # Get QR-H2H
    async def get_qr(
        self,
        transaction_id: str
    ) -> GetQRResponse:
        data = await self._handle_response(
            method="GET",
            url=f"/h2h/{transaction_id}"
        )

        return GetQRResponse.model_validate(data)


    # Transactions
    # Get payment status
    async def get_payment(
        self,
        transaction_id: str
    ) -> GetPaymentResponse:
        data = await self._handle_response(
            method="GET",
            url=f"/transaction/{transaction_id}"
        )

        return GetPaymentResponse.model_validate(data)


    # Export transactions to CSV
    async def export_transactions_csv(
        self,
        request: ExportTransactionsCSVRequest
    ) -> ExportTransactionsCSVResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        headers = {
            "accept": "text/plain"
        }
        data = await self._handle_response(
            method="POST",
            url="/transaction/export/csv",
            payload=payload,
            headers=headers
        )

        return ExportTransactionsCSVResponse.model_validate(data)


    # Export transactions to Excel
    async def export_transactions_excel(
        self,
        request: ExportTransactionsExcelRequest
    ) -> ExportTransactionsExcelResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        headers = {
            "accept": "text/plain"
        }
        data = await self._handle_response(
            method="POST",
            url="/transaction/export/excel",
            payload=payload,
            headers=headers
        )

        return ExportTransactionsExcelResponse.model_validate(data)


    # Export transactions to JSON
    async def export_transactions_json(
        self,
        request: ExportTransactionsJSONRequest
    ) -> list[ExportTransactionsJSONResponseData]:
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        headers = {
            "accept": "text/plain"
        }
        data = await self._handle_response(
            method="POST",
            url="/transaction/export/json",
            payload=payload,
            headers=headers
        )

        return ExportTransactionsJSONResponse.model_validate(data).root


    # Balances
    # Get balances
    async def get_balances(self) -> list[GetBalancesResponseData]:
        data = await self._handle_response(
            method="GET",
            url="/balance/all"
        )

        return GetBalancesResponse.model_validate(data).root


    # Cancels
    # Cancel supported
    async def cancel_supported(
        self,
        transaction_id: str,
        amount: float | None = None
    ) -> CancelSupportedResponse:
        url = f"/transaction/{transaction_id}/cancel-supported"

        if amount is not None:
            url += f"?amount={amount}"

        data = await self._handle_response(
            method="GET",
            url=url
        )

        return CancelSupportedResponse.model_validate(data)


    # Cancel transaction
    async def cancel_transaction(
        self,
        transaction_id: str
    ) -> CancelTransactionResponse:
        data = await self._handle_response(
            method="POST",
            url=f"/transaction/{transaction_id}/cancel"
        )

        return CancelTransactionResponse.model_validate(data)


    # Cancel transaction partial
    async def cancel_transaction_partially(
        self,
        transaction_id: str,
        amount: float,
        idempotency_key: str | uuid.UUID | None = None
    ) -> CancelTransactionPartiallyResponse:
        idempotency_key = str(idempotency_key or uuid.uuid4())
        payload: dict[str, float] = {
            "amount": amount
        }
        headers = {
            "Idempotency-Key": idempotency_key
        }
        data = await self._handle_response(
            method="POST",
            url=f"/transaction/{transaction_id}/cancel-partial",
            payload=payload,
            headers=headers
        )

        return CancelTransactionPartiallyResponse.model_validate(data)


    # Withdrawals
    # Withdraw card(RU)
    async def withdraw_card(
        self,
        headers: WithdrawCardHeaders,
        request: WithdrawCardRequest
    ) -> WithdrawCardResponse:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        payload = request.model_dump(
            by_alias=True,
            mode="json",
            exclude_none=True
        )
        data = await self._handle_response(
            method="POST",
            url="/api/v1/payouts/card-rub",
            payload=payload,
            headers=headers,
            replace_headers=True
        )

        return WithdrawCardResponse.model_validate(data)


    # Get cards
    async def get_cards(
        self,
        headers: GetCardsHeaders,
        only_active: bool | None = None
    ) -> list[GetCardsResponseData]:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        url = "/api/v1/cards"

        if only_active is not None:
            url += f"?onlyActive={only_active}"

        data = await self._handle_response(
            method="GET",
            url=url,
            headers=headers,
            replace_headers=True
        )

        return GetCardsResponse.model_validate(data).root


    # Withdraw crypto wallet
    async def withdraw_crypto_wallet(
        self,
        headers: WithdrawCryptoWalletHeaders,
        request: WithdrawCryptoWalletRequest
    ) -> WithdrawCryptoWalletResponse:
        payload = request.model_dump(
            by_alias=True,
            mode="json"
        )
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="POST",
            url="/api/v1/payouts/crypto",
            payload=payload,
            headers=headers,
            replace_headers=True
        )

        return WithdrawCryptoWalletResponse.model_validate(data)


    # Get crypto wallets
    async def get_crypto_wallets(
        self,
        headers: GetCryptoWalletsHeaders,
        page: int | None = None,
        size: int | None = None,
        show_only_active: bool | None = None
    ) -> GetCryptoWalletsResponse:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        url = "/api/v1/wallets"
        queries = {
            "page": page,
            "size": size,
            "showOnlyActive": str(show_only_active).lower() if show_only_active is not None else None
        }
        count = 0

        for query, value in queries.items():

            if value is not None:
                if count == 0:
                    url += f"?{query}={value}"
                else:
                    url += f"&{query}={value}"

                count += 1

        data = await self._handle_response(
            method="GET",
            url=url,
            headers=headers,
            replace_headers=True
        )

        return GetCryptoWalletsResponse.model_validate(data)


    # Withdraw SBP
    async def withdraw_sbp(
        self,
        headers: WithdrawSBPHeaders,
        request: WithdrawSBPRequest   
    ) -> WithdrawSBPResponse:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        payload = request.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="POST",
            url="/api/v1/payouts/sbp-rub",
            payload=payload,
            headers=headers,
            replace_headers=True
        )

        return WithdrawSBPResponse.model_validate(data)


    # Get SBP recipients
    async def get_sbp_recipients(
        self,
        headers: GetSBPRecipientsHeaders
    ) -> list[GetSBPRecipientsResponseData]:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="GET",
            url="/api/v1/sbp-recipients",
            headers=headers,
            replace_headers=True
        )

        return GetSBPRecipientsResponse.model_validate(data).root


    # Get SBP banks
    async def get_sbp_banks(
        self,
        headers: GetSBPBanksHeaders
    ) -> list[GetSBPBanksResponseData]:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="GET",
            url="/api/v1/sbp-banks",
            headers=headers,
            replace_headers=True
        )

        return GetSBPBanksResponse.model_validate(data).root


    # Withdraw steam
    async def withdraw_steam(
        self,
        headers: WithdrawSteamHeaders,
        request: WithdrawSteamRequest
    ) -> WithdrawSteamResponse:
        headers = headers.model_dump(
            by_alias=True,
            mode="json"
        )
        payload = request.model_dump(
            by_alias=True,
            mode="json"
        )
        data = await self._handle_response(
            method="POST",
            url="/api/v1/payouts/steam-rub",
            payload=payload,
            headers=headers,
            replace_headers=True
        )

        return WithdrawSteamResponse.model_validate(data)