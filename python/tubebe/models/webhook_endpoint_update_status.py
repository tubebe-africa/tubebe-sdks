# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

WebhookEndpointUpdateStatus = Literal["disabled", "enabled"]

WEBHOOK_ENDPOINT_UPDATE_STATUS_VALUES: set[WebhookEndpointUpdateStatus] = {
    "disabled",
    "enabled",
}


def check_webhook_endpoint_update_status(value: str) -> WebhookEndpointUpdateStatus:
    if value in WEBHOOK_ENDPOINT_UPDATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(WebhookEndpointUpdateStatus, value)
