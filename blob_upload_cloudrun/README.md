# Flask webapp deployment on Cloud Run

Webapp that allows uploading .txt files to GCS and downloading the result processed by the Cloud Function.

---

## Prerequisites

Buckets `miruta` and `miruta-output` created and Cloud Function deployed.

---

## Deployment

From the `webapp` folder:

```
gcloud run deploy webapp-indexador --source=. --region=europe-west1 --platform=managed --allow-unauthenticated --port=8080
```

With `--source=.` GCP builds the image automatically without needing a Dockerfile. When finished it returns the public URL of the service.

---

## Cleanup

```
gcloud run services delete webapp-indexador --region=europe-west1
```
