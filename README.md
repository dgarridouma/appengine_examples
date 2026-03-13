# GCP App Engine and Cloud Run Examples

A collection of practical Python examples for deploying web applications on Google Cloud Platform using App Engine and Cloud Run. Each folder is an independent project that can be deployed on its own.

---

## Repository Structure

```
appengine_examples/
├── helloworld_appengine/    # Basic hello world web app on App Engine
├── sensehat_appengine/      # Raspberry Pi Sense HAT data app on App Engine
└── blob_upload_cloudrun/    # File upload to Cloud Storage via a web interface on Cloud Run
```

---

## Prerequisites

- [Python 3.9+](https://www.python.org/)
- [Google Cloud SDK (gcloud CLI)](https://cloud.google.com/sdk/docs/install)
- A [Google Cloud account](https://cloud.google.com/free) with a project created and billing enabled

---

## Examples

### `helloworld_appengine`

A minimal Flask web application deployed on App Engine Standard. A good starting point to verify that the local environment and GCP project are configured correctly for App Engine deployments.

**Runtime:** App Engine Standard

**Run locally:**
```bash
cd helloworld_appengine
pip install -r requirements.txt
python main.py
```

**Deploy:**
```bash
cd helloworld_appengine
gcloud app deploy
```

---

### `sensehat_appengine`

A web application that displays sensor data from a Raspberry Pi Sense HAT emulator (temperature, humidity, pressure) and serves it through an App Engine application.

**Runtime:** App Engine Standard

**Deploy:**
```bash
cd sensehat_appengine
gcloud app deploy
```

---

### `blob_upload_cloudrun`

A web application (HTML + Python) deployed on Cloud Run that allows uploading files to a Google Cloud Storage bucket through a browser interface.

**Runtime:** Cloud Run

**Deploy:**
```bash
cd blob_upload_cloudrun
gcloud run deploy blob-upload-cloudrun \
  --source . \
  --region YOUR_REGION \
  --allow-unauthenticated
```

> Replace `YOUR_REGION` with your preferred region, e.g. `europe-west1`.

> Note: the Cloud Storage bucket name and project credentials should be set as environment variables in the Cloud Run configuration, not hardcoded in the source.

---

## Managing Credentials

Never hardcode credentials in your source code. The recommended approach for each environment is:

- **Local development:** use [Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials) by running `gcloud auth application-default login`
- **App Engine:** the default service account has access to resources in the same project; grant it the required IAM roles
- **Cloud Run:** assign the appropriate IAM roles to the service account and pass configuration via environment variables using the `--set-env-vars` flag or through the GCP Console

---

## Resources

- [App Engine documentation](https://cloud.google.com/appengine/docs)
- [App Engine Python runtime](https://cloud.google.com/appengine/docs/standard/python3)
- [Cloud Run documentation](https://cloud.google.com/run/docs)
- [Cloud Storage client library for Python](https://cloud.google.com/storage/docs/reference/libraries#client-libraries-install-python)
- [GCP IAM and credentials](https://cloud.google.com/iam/docs)

---

## Author

**dgarridouma** · [GitHub](https://github.com/dgarridouma)
