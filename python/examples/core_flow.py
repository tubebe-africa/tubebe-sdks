# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The sandbox core flow with the Python SDK: a supplier, a buyer and a carrier take one order from product to issued
invoice, with an electronic proof of delivery on the way (the same flow as the platform's smoke_flow.py).

Creates synthetic data in the SANDBOX and refuses any other environment. Needs three sandbox clients, one per role:

  TUBEBE_SUPPLIER_CLIENT_ID / TUBEBE_SUPPLIER_CLIENT_SECRET
  TUBEBE_BUYER_CLIENT_ID    / TUBEBE_BUYER_CLIENT_SECRET
  TUBEBE_CARRIER_CLIENT_ID  / TUBEBE_CARRIER_CLIENT_SECRET

  python examples/core_flow.py

TUBEBE_BASE_URL and TUBEBE_TOKEN_URL may point it at a mock server instead (never at production).
"""

from __future__ import annotations

import datetime
import os
import time

import tubebe
from tubebe.api.commerce import accept_order, create_offer, create_order, create_product, get_order, get_trade
from tubebe.api.events import list_events
from tubebe.api.money import create_invoice, issue_invoice
from tubebe.api.movement import create_delivery, create_shipment, dispatch_shipment, get_delivery_code
from tubebe.api.network import create_location, get_own_organization
from tubebe.models import (
    DeliveryCreate,
    GeoPoint,
    InvoiceCreate,
    InvoiceCreateLinesItem,
    LocationCreate,
    Money,
    OfferCreate,
    OrderAccept,
    OrderCreate,
    OrderCreateLinesItem,
    ProductCreate,
    ProofOfDelivery,
    Quantity,
    ShipmentCreate,
    ShipmentCreateLinesItem,
)


def role(name: str) -> tubebe.AuthenticatedClient:
    client_id = os.environ.get(f"TUBEBE_{name}_CLIENT_ID")
    client_secret = os.environ.get(f"TUBEBE_{name}_CLIENT_SECRET")
    if not client_id or not client_secret:
        raise SystemExit(f"set TUBEBE_{name}_CLIENT_ID and TUBEBE_{name}_CLIENT_SECRET")
    base_url = os.environ.get("TUBEBE_BASE_URL") or None
    if base_url and "api.tubebe.africa" in base_url:
        raise SystemExit("this example creates data: sandbox or a mock server only")
    return tubebe.connect(
        environment="sandbox",
        client_id=client_id,
        client_secret=client_secret,
        base_url=base_url,
        token_url=os.environ.get("TUBEBE_TOKEN_URL") or None,
        user_agent="core-flow-example",
    )


def kes(amount: str) -> Money:
    return Money(amount=amount, currency="KES")


def qty(value: str) -> Quantity:
    return Quantity(value=value, unit="EA")


def main() -> None:
    supplier, buyer, carrier = role("SUPPLIER"), role("BUYER"), role("CARRIER")
    stamp = time.strftime("%Y%m%d%H%M%S")

    # The operations return the model; errors raise tubebe.ApiError. The types say "| None" (the generator's
    # convention), hence the asserts.
    s = get_own_organization.sync(client=supplier)
    b = get_own_organization.sync(client=buyer)
    c = get_own_organization.sync(client=carrier)
    assert s and b and c
    print(f"supplier {s.id}, buyer {b.id}, carrier {c.id}")

    # Supplier: a warehouse, a product and a buyer-specific price.
    warehouse = create_location.sync(client=supplier, body=LocationCreate(name=f"Example warehouse {stamp}", kind="warehouse"))
    product = create_product.sync(
        client=supplier, body=ProductCreate(name=f"Example maize flour {stamp}", sku=f"EX-{stamp}", base_unit="EA", tax_code="B")
    )
    assert warehouse and product
    create_offer.sync(client=supplier, body=OfferCreate(product_id=product.id, unit_price=kes("90.00"), buyer_id=b.id))

    # Buyer: a shop, then the order. Repeating the POST with the same Idempotency-Key replays it; nothing is duplicated.
    shop = create_location.sync(
        client=buyer, body=LocationCreate(name=f"Example shop {stamp}", kind="store", geo=GeoPoint(lat=-1.2921, lng=36.8219))
    )
    assert shop
    order_body = OrderCreate(
        supplier_id=s.id,
        currency="KES",
        ship_to_location_id=shop.id,
        number=f"PO-{stamp}",
        lines=[OrderCreateLinesItem(line_id="1", product_id=product.id, quantity=qty("10"))],
    )
    key = f"example-order-{stamp}"
    order = create_order.sync(client=buyer, body=order_body, idempotency_key=key)
    again = create_order.sync_detailed(client=buyer, body=order_body, idempotency_key=key)
    assert order
    print(f"order {order.id}; repeated POST replayed: {tubebe.was_replayed(again)}")

    # Supplier accepts and books the carrier.
    accepted = accept_order.sync(order.id, client=supplier, body=OrderAccept(promised_delivery_date=datetime.date(2030, 1, 15)))
    shipment = create_shipment.sync(
        client=supplier,
        body=ShipmentCreate(
            order_ids=[order.id],
            carrier_id=c.id,
            origin_location_id=warehouse.id,
            destination_location_id=shop.id,
            number=f"DES-{stamp}",
            lines=[ShipmentCreateLinesItem(order_id=order.id, line_id="1", quantity=qty("10"))],
        ),
    )
    assert accepted and shipment

    # Carrier dispatches; the buyer gives the delivery code to the driver; the carrier records the ePOD.
    dispatch_shipment.sync(shipment.id, client=carrier)
    code = get_delivery_code.sync(shipment.id, client=buyer)
    assert code
    delivery = create_delivery.sync(
        client=carrier,
        body=DeliveryCreate(
            shipment_id=shipment.id,
            status="completed",
            proof=ProofOfDelivery(otp=code.code, geo=GeoPoint(lat=-1.29215, lng=36.82195)),
        ),
    )
    assert delivery
    verified = delivery.proof.otp_verified if isinstance(delivery.proof, ProofOfDelivery) else None
    print(f"delivery {delivery.id}: otp verified {verified}")

    # Typed problem errors: the carrier may not see the order.
    try:
        get_order.sync(order.id, client=carrier)
    except tubebe.ApiError as e:
        print(f"carrier cannot see the order ({e.status} {e.code})")

    # Supplier invoices the delivered goods and issues the invoice (KRA eTIMS validation is asynchronous: 202).
    invoice = create_invoice.sync(
        client=supplier,
        body=InvoiceCreate(
            buyer_id=b.id,
            currency="KES",
            number=f"INV-{stamp}",
            order_ids=[order.id],
            delivery_ids=[delivery.id],
            lines=[
                InvoiceCreateLinesItem(
                    line_id="1",
                    product_id=product.id,
                    order_id=order.id,
                    order_line_id="1",
                    description="Maize flour",
                    quantity=qty("10"),
                    unit_price=kes("90.00"),
                )
            ],
        ),
    )
    assert invoice
    issue_invoice.sync(invoice.id, client=supplier)
    print(f"invoice {invoice.id}: total {invoice.total.amount if invoice.total else '?'}")

    # The trade, and its events page by page.
    if isinstance(accepted.trade_id, str):
        trade = get_trade.sync(accepted.trade_id, client=buyer)
        assert trade
        print(f"trade {trade.id}: {trade.status}")
        types = {e.type_ for e in tubebe.paginate(list_events.sync, client=supplier, trade_id=accepted.trade_id, limit=100)}
        print("events:", ", ".join(sorted(types)))


if __name__ == "__main__":
    main()
