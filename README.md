# SAM Lambda API Gateway

A simple AWS serverless application that exposes a Lambda function via API Gateway. The function responds to GET requests at `/hello` with a JSON message.

Built with AWS SAM (Serverless Application Model) for easy local development and deployment.

## Prerequisites

Before you begin, make sure you have the following installed:

| Tool | Version | Purpose |
|------|---------|--------|
| [Python](https://www.python.org/downloads/) | 3.12 | Lambda runtime |
| [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html) | Latest | Build, test, and deploy |
| [Docker](https://www.docker.com/products/docker-desktop/) | Latest | Local Lambda invocation |
| [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) | v2 | AWS credential configuration |

### Verify installations

```bash
python3 --version
# Python 3.12.x

sam --version
# SAM CLI, version 1.x.x

docker --version
# Docker version 2x.x.x

aws --version
# aws-cli/2.x.x
```

### AWS credentials

Configure your AWS credentials before deploying:

```bash
aws configure
```

You'll be prompted for your Access Key ID, Secret Access Key, default region, and output format.

## Project Structure

```
.
├── README.md              # This file — project documentation
├── template.yaml          # SAM template defining Lambda + API Gateway
├── events/
│   └── event.json         # Sample API Gateway event for local testing
├── src/
│   ├── __init__.py        # Python package marker
│   ├── app.py             # Lambda function handler
│   └── requirements.txt   # Python dependencies
└── tests/
    ├── __init__.py
    ├── unit/              # Unit and property-based tests
    │   └── __init__.py
    └── smoke/             # Template and structure validation tests
        └── __init__.py
```

## Setup

Clone the repository and navigate to the project directory:

```bash
cd lambda-function-troubleshoot
```

No additional dependency installation is required for building — SAM CLI handles dependencies during the build step.

## Build

Use SAM CLI to build the application. This packages the Lambda function code and resolves dependencies:

```bash
sam build
```

**Expected output:**

```
Building codeuri: /path/to/project/src runtime: python3.12 architecture: x86_64 handler: app.lambda_handler
Running PythonPipBuilder:ResolveDependencies
Running PythonPipBuilder:CopySource

Build Succeeded

Built Artifacts  : .aws-sam/build
Built Template   : .aws-sam/build/template.yaml
```

After a successful build, artifacts are placed in the `.aws-sam/build/` directory.

## Local Invocation

You can test the Lambda function locally using SAM CLI and Docker. Make sure Docker is running before executing this command.

### Invoke with sample event

```bash
sam local invoke HelloWorldFunction --event events/event.json
```

**Expected output:**

```json
{"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": "{\"message\": \"Hello from Lambda!\"}"}
```

The function receives the API Gateway proxy event from `events/event.json` and returns a JSON response with:
- `statusCode`: 200 (success)
- `headers`: Content-Type set to application/json
- `body`: A JSON string containing a `message` field

### Start a local API (optional)

You can also start a local API Gateway endpoint for testing with a browser or curl:

```bash
sam local start-api
```

Then in another terminal:

```bash
curl http://127.0.0.1:3000/hello
```

**Expected output:**

```json
{"message": "Hello from Lambda!"}
```

## Deployment

Deploy the application to AWS using the guided deployment flow. This walks you through configuration options interactively.

### Deploy with guided mode

```bash
sam deploy --guided
```

You'll be prompted for:
- **Stack Name** — a name for your CloudFormation stack (e.g., `sam-hello-world`)
- **AWS Region** — the region to deploy to (e.g., `us-east-1`)
- **Confirm changes before deploy** — review the changeset before applying
- **Allow SAM CLI IAM role creation** — allow SAM to create necessary IAM roles
- **HelloWorldFunction has no authentication** — acknowledge the function is publicly accessible
- **Save arguments to configuration file** — saves your choices to `samconfig.toml` for future deploys

**Expected successful completion:**

```
CloudFormation outputs from deployed stack
---------------------------------------------
Outputs
---------------------------------------------
Key                 HelloWorldApi
Description         API Gateway endpoint URL for the Hello World function
Value               https://abc123def.execute-api.us-east-1.amazonaws.com/Prod/hello/

Key                 HelloWorldFunction
Description         Hello World Lambda Function ARN
Value               arn:aws:lambda:us-east-1:123456789012:function:sam-hello-world-HelloWorldFunction-AbCdEf
---------------------------------------------

Successfully created/updated stack - sam-hello-world in us-east-1
```

The stack reaches **CREATE_COMPLETE** (first deploy) or **UPDATE_COMPLETE** (subsequent deploys) when deployment succeeds.

### Subsequent deploys

After the first guided deployment, your settings are saved in `samconfig.toml`. For future deploys, simply run:

```bash
sam build && sam deploy
```

### Test the deployed endpoint

Once deployed, test the live endpoint using the URL from the deployment output:

```bash
curl https://abc123def.execute-api.us-east-1.amazonaws.com/Prod/hello/
```

**Expected output:**

```json
{"message": "Hello from Lambda!"}
```

## Cleanup

To delete the deployed stack and all associated AWS resources:

```bash
sam delete
```

This removes the CloudFormation stack, Lambda function, API Gateway, and related resources.
