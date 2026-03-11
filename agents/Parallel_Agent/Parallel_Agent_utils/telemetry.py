
import os
import logging


def setup_telemetry():
    """ Configure open_telemetry and genai_telemetry with GCS upload.. """
    
    os.environ.setdefault("GOOGLE_CLOUD_AGENT_ENGINE_TELEMETRY" "true" )
    
    bucket= os.environ.get("Log_bucket_name")
    capture_content= os.environ.setdefault(
        "OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT", 'false'
    )
    
    if bucket and capture_content != 'false':
        logging.info(
            """prompt-response logging enabled - mode: NO_CONTENT """
        )
        os.environ["OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT"] = 'NO_CONTENT'
        os.environ.setdefault('OTEL_INSTRUMENTATION_GENAI_UPLOAD_FORMAT', "jsonl")
        os.environ.setdefault("OTEL_INSTRUMENTATION_GENAI_COMPLETION_HOOK",  'upload')
        os.environ.setdefault(
            "OTEL_SEMCONV_STABLITY_OPT_IN", 'gen_ai_latest_experimental'
        )
        commit_sha= os.environ.get("COMMIT_SHA", 'dev')
        os.environ.setdefault(
            'OTEL_RESOURCE_ATTRIBUTES',
            F'service.namespace=my-agent-deployment,service.version={commit_sha}'
        )
        path= os.environ.get("GENAI_TELEMETRY_PATH", 'completions')
        os.environ.setdefault(
            "OTEL_INSTRUMENTATION_GENAI_UPLOAD_BASE_PATH",
            F'gs://{bucket}/{path}',
        )
    else:
        logging.info(
            """Prompt-response logging disabled (set LOGS_BUCKET_NAME=gs://your-bucket and OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=NO_CONTENT to enable)"""
        )
        