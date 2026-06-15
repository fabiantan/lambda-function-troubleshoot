"""
AWS Lambda handler for the SAM Lambda API Gateway application.

This module provides a single Lambda function handler that processes
API Gateway proxy integration events and returns JSON responses.
"""

import json


def lambda_handler(event, context):
    """
    Process an API Gateway proxy event and return a structured JSON response.

    Args:
        event: API Gateway proxy integration event containing httpMethod, path,
               headers, queryStringParameters, body, etc.
        context: Lambda runtime context (requestId, functionName, memoryLimitInMB, etc.)

    Returns:
        dict with keys:
            - statusCode (int): HTTP status code (200 for success, 500 for errors)
            - headers (dict): Response headers including Content-Type
            - body (str): JSON-serialized response body
    """
    # Top-level try/except catches all unhandled exceptions to prevent
    # Lambda from returning raw error responses that could expose internal
    # implementation details (file paths, stack traces, class names).
    try:
        # Normal processing logic - return a successful JSON response
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"message": "hello from lambda. i am fabian!"})
        }
    except Exception as e:
        # Log the full exception for debugging purposes.
        # print() output goes to CloudWatch Logs, giving developers
        # visibility into errors without exposing details to API consumers.
        print(f"Error processing request: {e}")

        # Return a safe error response with a generic message.
        # This ensures clients receive a well-structured response
        # without leaking internal details like file paths or stack traces.
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "An internal error occurred"})
        }
