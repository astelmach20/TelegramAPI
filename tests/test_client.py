import ssl

from rabbit_mq.client import BaseClient


def test_broker_link_verifies_the_certificate_and_allows_tls_1_3():
    client = BaseClient("user", "password", "b-1234")

    assert client.ssl_context.verify_mode is ssl.CERT_REQUIRED
    assert client.ssl_context.check_hostname is True
    assert client.ssl_context.maximum_version in (
        ssl.TLSVersion.MAXIMUM_SUPPORTED,
        ssl.TLSVersion.TLSv1_3,
    )
    assert client.url == "amqps://user:password@b-1234.mq.us-east-2.amazonaws.com:5671"
