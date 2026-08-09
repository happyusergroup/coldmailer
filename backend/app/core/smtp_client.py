import smtplib


class SMTPClient:
    @staticmethod
    def test_connection(
        host: str,
        port: int,
        username: str,
        password: str,
        use_ssl: bool,
        use_tls: bool,
    ):
        if use_ssl:
            server = smtplib.SMTP_SSL(host, port, timeout=15)
        else:
            server = smtplib.SMTP(host, port, timeout=15)

        try:
            if use_tls:
                server.starttls()

            server.login(username, password)

            return True, "SMTP подключение успешно"

        except Exception as e:
            return False, str(e)

        finally:
            server.quit()
