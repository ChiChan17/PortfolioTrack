import os
from decimal import Decimal

import boto3


def send_price_drop_alert(
    recipient: str,
    ticker: str,
    current_price: Decimal,
    threshold_pct: Decimal,
) -> str:
    sender = os.getenv("SES_FROM_EMAIL")
    if not sender:
        raise RuntimeError("SES_FROM_EMAIL must be configured before sending alerts.")

    region = os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION")
    client = boto3.client("ses", region_name=region) if region else boto3.client("ses")
    response = client.send_email(
        Source=sender,
        Destination={"ToAddresses": [recipient]},
        Message={
            "Subject": {"Data": f"{ticker} price drop alert"},
            "Body": {
                "Text": {
                    "Data": (
                        f"{ticker} is trading at ${current_price}. "
                        f"Your {threshold_pct}% drop alert threshold was exceeded."
                    )
                }
            },
        },
    )
    return response["MessageId"]
