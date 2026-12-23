from app.conf.environ import env


# Sentry
# https://sentry.io/for/django/

SENTRY_DSN = env("SENTRY_DSN", cast=str, default="")

if not env("DEBUG") and len(SENTRY_DSN):
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration

    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[DjangoIntegration()],
        release=env("RELEASE", cast=str, default="") or None,
        data_collection={  # credentials and personal data stay out of the events
            "cookies": {"mode": "off"},
            "database_query_data": False,
            "http_bodies": [],
            "queues": False,
            "stack_frame_variables": {"mode": "denylist"},
            "user_info": False,
        },
    )
